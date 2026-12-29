#!/usr/bin/env python3
"""Matrix of smoke-catalog.yml: which published artifacts to boot for the given image ids.

Usage: smoke_plan.py ID...    prints {"smoke": [...], "pending": [...]}

A release moves latest/ only after its tests pass. When they failed, the version of the image
repository (VERSION on main) is "pending": published, but not served by latest/. It is then the
one to test, and to promote if it passes. Not pending:
- another version published by hand (older OpenStack series);
- a version published before latest.json was last written: latest/ was moved away from it on
  purpose (rollback in the admin);
- a version with fewer variants than the current one: one of its builds failed.
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

CDN = "https://images.openimages.cloud"
# The pointer is read from the public bucket: a read through the CDN would cache it for 5 minutes.
STORAGE = "https://s3.gva2.infomaniak.cloud/c0862b7f7b6849508bbcd74fb00e7fe2:"
CONTRACTS = {"flatcar": "flatcar", "talos-linux": "talos", "opnsense": "appliance", "cirros": "minimal"}


def read(url):
    """Returns (body, Last-Modified as a datetime or None)."""
    req = urllib.request.Request(url, headers={"User-Agent": "openimages-ci"})
    with urllib.request.urlopen(req, timeout=30) as r:
        modified = r.headers.get("Last-Modified")
        return r.read().decode(), parsedate_to_datetime(modified) if modified else None


def get(url):
    body, modified = read(url)
    return json.loads(body), modified


def wanted(image):
    """VERSION on the main branch of the image repository."""
    repo = image["repo"].removeprefix("https://github.com/").strip("/")
    return read(f"https://raw.githubusercontent.com/{repo}/main/VERSION")[0].strip()


def built(version):
    at = datetime.fromisoformat(version["built_at"].replace("Z", "+00:00"))
    return at if at.tzinfo else at.replace(tzinfo=timezone.utc)


def variants(version):
    return {a.get("variant") for a in version["artifacts"]}


def choose(versions, latest, moved_at, target):
    """(version to test, pending?) from versions.json, latest.json, its date and VERSION."""
    by_name = {v["version"]: v for v in versions}
    new, current = by_name.get(target), by_name[latest]
    if new and new is not current and moved_at and built(new) > moved_at and variants(new) >= variants(current):
        return new, True
    return current, False


def plan(images, ids):
    smoke, pending = [], []
    for img in images:
        contract = CONTRACTS.get(img["id"], "full")
        # Service images have no login user and cannot be smoked this way, except Talos (API).
        if img["id"] not in ids or not (img.get("login_user") or contract == "talos"):
            continue
        versions = get(f"{CDN}/{img['id']}/versions.json")[0]["versions"]
        pointer, moved_at = get(f"{STORAGE}{img['id']}/latest.json")
        version, is_pending = choose(versions, pointer["version"], moved_at, wanted(img))
        if is_pending:
            pending.append({"os_name": img["id"], "version": version["version"]})
        for a in version["artifacts"]:
            variant = a.get("variant") or ""
            smoke.append({
                "os_name": img["id"], "version": version["version"], "filename": a["filename"],
                "variant": variant, "login_user": img.get("login_user") or "talos",
                "contract": contract, "pending": is_pending,
                # Read back by oic-admin and by the status page: "<id>" or "<id>/<variant>".
                "label": img["id"] + (f"/{variant}" if variant else ""),
            })
    return {"smoke": smoke, "pending": pending}


if __name__ == "__main__":
    print(json.dumps(plan(get(f"{CDN}/index.json")[0]["images"], set(sys.argv[1:]))))
