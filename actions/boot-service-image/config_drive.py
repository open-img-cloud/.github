#!/usr/bin/env python3
"""Writes the tree of a Nova config drive.

Usage: config_drive.py TREE PUBLIC_KEY_FILE [FILES_DIR]

Every file under FILES_DIR is injected at the same absolute path in the guest, through the
"files" list of meta_data.json: what Nova does with the files Octavia and Trove pass.
"""
import json
import pathlib
import sys
import uuid


def main(tree, key_file, files_dir=None):
    latest, content = pathlib.Path(tree, "openstack/latest"), pathlib.Path(tree, "openstack/content")
    latest.mkdir(parents=True)
    content.mkdir()
    files = []
    if files_dir:
        root = pathlib.Path(files_dir)
        for n, src in enumerate(sorted(p for p in root.rglob("*") if p.is_file())):
            name = f"{n:04d}"
            (content / name).write_bytes(src.read_bytes())
            files.append({"path": f"/{src.relative_to(root)}", "content_path": f"/content/{name}"})
    meta = {
        "uuid": str(uuid.uuid4()),
        "name": "oic-boot-test",
        "hostname": "oic-boot-test",
        "public_keys": {"oic-boot-test": pathlib.Path(key_file).read_text()},
        "files": files,
    }
    (latest / "meta_data.json").write_text(json.dumps(meta))


if __name__ == "__main__":
    main(*sys.argv[1:])
