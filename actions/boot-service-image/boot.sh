#!/usr/bin/env bash
# Boots $IMAGE and runs $CHECK_SCRIPT against it. The inputs are described in action.yml.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
WORK_DIR=$(mktemp -d)
FILES_DIR="$WORK_DIR/files"
mkdir -p "$FILES_DIR" "$WORK_DIR/bin"
export WORK_DIR FILES_DIR

finish() {
  local rc=$?
  [[ ! -f "$WORK_DIR/qemu.pid" ]] || kill "$(cat "$WORK_DIR/qemu.pid")" 2>/dev/null || true
  if (( rc != 0 )); then
    echo "::group::Guest console (last 300 lines)"
    tail -n 300 "$WORK_DIR/console.log" 2>/dev/null || true
    echo "::endgroup::"
  fi
  rm -rf "$WORK_DIR"
}
trap finish EXIT

# RSA: every sshd of the catalog accepts it, and Nova key pairs are often RSA.
ssh-keygen -q -t rsa -b 3072 -N '' -C oic-boot-test -f "$WORK_DIR/key"

if [[ -n "${PREPARE_SCRIPT:-}" ]]; then
  bash "$PREPARE_SCRIPT"
fi
python3 "$here/config_drive.py" "$WORK_DIR/config-drive" "$WORK_DIR/key.pub" "$FILES_DIR"
genisoimage -quiet -J -r -V config-2 -o "$WORK_DIR/config.iso" "$WORK_DIR/config-drive"
qemu-img create -q -f qcow2 -F qcow2 -b "$(realpath "$IMAGE")" "$WORK_DIR/root.qcow2"

disks=(-drive "file=$WORK_DIR/root.qcow2,format=qcow2,if=virtio")
if (( ${DATA_DISK_GB:-0} > 0 )); then
  qemu-img create -q -f qcow2 "$WORK_DIR/data.qcow2" "${DATA_DISK_GB}G"
  disks+=(-drive "file=$WORK_DIR/data.qcow2,format=qcow2,if=virtio")
fi

# The guest gets an address in 169.254.169.0/24 so that QEMU can answer for the metadata
# service itself, without a listener on port 80 of the runner (which has its own metadata
# service at that address). 169.254.169.1 is the runner, seen from the guest.
ssh_port=${SSH_PORT:-2222}
chmod +x "$here/metadata.sh"
net="user,id=net0,net=169.254.169.0/24,host=169.254.169.1,dns=169.254.169.3,dhcpstart=169.254.169.15"
net+=",guestfwd=tcp:169.254.169.254:80-cmd:$here/metadata.sh $WORK_DIR/key.pub"
net+=",hostfwd=tcp:127.0.0.1:$ssh_port-:22"
for port in ${FORWARD_PORTS:-}; do
  net+=",hostfwd=tcp:127.0.0.1:$port-:$port"
done

if [[ -w /dev/kvm ]]; then
  accel=(-accel kvm -cpu host)
else
  echo "::warning::/dev/kvm is not usable, emulating the CPU: this is slow"
  accel=(-accel tcg -cpu max)
fi

qemu-system-x86_64 -machine pc "${accel[@]}" -smp 2 -m "$MEMORY_MB" \
  "${disks[@]}" -drive "file=$WORK_DIR/config.iso,format=raw,if=ide,media=cdrom,readonly=on" \
  -netdev "$net" -device virtio-net-pci,netdev=net0 -device virtio-rng-pci \
  -display none -monitor "unix:$WORK_DIR/monitor,server=on,wait=off" -serial "file:$WORK_DIR/console.log" \
  -daemonize -pidfile "$WORK_DIR/qemu.pid"

# `guest <command>`, for the check script.
cat > "$WORK_DIR/bin/guest" <<GUEST
#!/usr/bin/env bash
exec ssh -i "$WORK_DIR/key" -p $ssh_port -o BatchMode=yes -o IdentitiesOnly=yes \\
  -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR \\
  -o ConnectTimeout=10 -o ServerAliveInterval=15 "$LOGIN_USER@127.0.0.1" "\$@"
GUEST
chmod +x "$WORK_DIR/bin/guest"
# `monitor <command>`: QEMU monitor, to plug a network card in the running guest for example.
cat > "$WORK_DIR/bin/monitor" <<MONITOR
#!/usr/bin/env python3
import socket, sys
s = socket.socket(socket.AF_UNIX)
s.settimeout(20)
s.connect("$WORK_DIR/monitor")
def answer():
    out = b""
    while not out.endswith(b"(qemu) "):
        out += s.recv(4096)
    return out.decode(errors="replace")
answer()
s.sendall(" ".join(sys.argv[1:]).encode() + b"\\n")
# The monitor echoes the command on the first line, then prints errors, if any.
out = answer().split("\\n", 1)[1].removesuffix("(qemu) ").strip()
print(out, end="")
sys.exit("Error" in out)
MONITOR
chmod +x "$WORK_DIR/bin/monitor"
export PATH="$WORK_DIR/bin:$PATH"

start=$SECONDS
until guest true 2>"$WORK_DIR/ssh.err"; do
  if ! kill -0 "$(cat "$WORK_DIR/qemu.pid")" 2>/dev/null; then
    echo "::error::QEMU stopped before the guest answered"
    exit 1
  fi
  if (( SECONDS - start > TIMEOUT_S )); then
    echo "::error::no SSH login as $LOGIN_USER after ${TIMEOUT_S}s: $(tail -n1 "$WORK_DIR/ssh.err")"
    exit 1
  fi
  sleep 3
done
echo "SSH login as $LOGIN_USER after $(( SECONDS - start ))s"

bash "$CHECK_SCRIPT"
echo "::notice::✅ $(basename "$IMAGE") boots and passes its checks"
