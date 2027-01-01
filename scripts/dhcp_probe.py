#!/usr/bin/env python3
"""Temporary diagnostic: time from boot to network of fresh instances in one region."""
import json, os, re, socket, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import openstack

region, tag, copies = sys.argv[1], sys.argv[2], int(sys.argv[3])
c = openstack.connect(region_name=region)
os.makedirs("out", exist_ok=True)
GUEST = r"""
echo "== uptime"; cat /proc/uptime
S=""; command -v sudo >/dev/null && S="sudo -n"; command -v doas >/dev/null && [ -z "$S" ] && S="doas -n"
echo "== journal"; $S journalctl -b -o short-monotonic --no-pager 2>/dev/null | grep -iE 'dhcp|lease|gained|carrier|link is up|router adv' | head -60
echo "== messages"; $S grep -iE 'dhcp|udhcpc|lease|carrier' /var/log/messages 2>/dev/null | head -60
echo "== cloud-init"; $S grep -iE 'dhcp|lease|Up [0-9.]+ seconds|url_helper|Used fallback|datasource' /var/log/cloud-init.log /var/log/cloud-init-output.log 2>/dev/null | head -80
echo "== datasource"; cloud-init status --long 2>/dev/null
echo "== addr"; ip -o addr 2>/dev/null
"""

for s in c.compute.servers():
    if s.name.startswith("dhcp-test-"):
        print("existing:", s.name, s.status, s.created_at)

def pick(pattern):
    found = sorted(i.name for i in c.image.images(visibility="public", status="active") if re.search(pattern, i.name, re.I))
    print(pattern, "->", found)
    return next(c.image.images(name=found[-1])) if found else None

images = {"debian-12": (pick(r"^debian.*12"), "debian"), "alpine": (pick(r"^alpine.*3\.24"), "alpine")}
flavor = next(f for f in c.compute.flavors() if f.name == "a2-ram4-disk20-perf1")
net = next(n for n in c.network.networks(name="ext-net1"))
subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", "id", "-C", tag], check=True)
c.compute.create_keypair(name=tag, public_key=open("id.pub").read().strip())
sg = c.network.create_security_group(name=tag, description=tag)
c.network.create_security_group_rule(security_group_id=sg.id, direction="ingress", ethertype="IPv4", protocol="tcp", port_range_min=22, port_range_max=22)

def run(job):
    label, (image, user), n = job
    name = f"{tag}-{label}-{n}"
    r = {"region": region, "name": name, "image": image.name}
    s = c.compute.create_server(name=name, image_id=image.id, flavor_id=flavor.id, key_name=tag,
                                networks=[{"uuid": net.id}], security_groups=[{"name": tag}])
    t0 = time.time()
    while s.status not in ("ACTIVE", "ERROR") and time.time() - t0 < 300:
        time.sleep(1); s = c.compute.get_server(s.id)
    r["status"] = s.status; active = time.time(); r["create_to_active"] = round(active - t0, 1)
    if s.status != "ACTIVE":
        return r
    ip = next(a["addr"] for v in s.addresses.values() for a in v if a["version"] == 4)
    while time.time() - active < 480 and "port22_s" not in r:
        try:
            socket.create_connection((ip, 22), 2).close(); r["port22_s"] = round(time.time() - active, 1)
        except OSError:
            time.sleep(1)
    guest = ""
    for _ in range(8):
        if "port22_s" not in r: break
        p = subprocess.run(["ssh", "-i", "id", "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null", "-o", "ConnectTimeout=8",
                            "-o", "BatchMode=yes", f"{user}@{ip}", "sh -s"], input=GUEST, capture_output=True, text=True)
        guest = p.stdout
        if "== addr" in guest: break
        time.sleep(8)
    r["key_login"] = "== addr" in guest
    con = c.compute.get_server_console_output(s.id)
    open(f"out/{name}.txt", "w").write(json.dumps(r) + "\n" + guest + "\n===== CONSOLE\n" + (con or {}).get("output", ""))
    return r

jobs = [(k, v, n) for n in range(copies) for k, v in images.items() if v[0]]
with ThreadPoolExecutor(len(jobs)) as ex:
    for r in ex.map(run, jobs):
        print("RESULT", json.dumps(r), flush=True)
