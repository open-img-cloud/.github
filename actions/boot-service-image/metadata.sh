#!/usr/bin/env bash
# One request of the EC2-style metadata service, on stdin/stdout. QEMU starts it for each
# connection of the guest to 169.254.169.254:80. Usage: metadata.sh <public key file>
read -r _ path _
while IFS= read -r line && [[ "${line%$'\r'}" != "" ]]; do :; done
reply() { printf 'HTTP/1.0 %s\r\nContent-Type: text/plain\r\nContent-Length: %d\r\nConnection: close\r\n\r\n%s' "$1" "${#2}" "$2"; }
case "$path" in
  /latest/meta-data/public-keys/0/openssh-key) reply '200 OK' "$(cat "$1")"$'\n' ;;
  *) reply '404 Not Found' '' ;;
esac
