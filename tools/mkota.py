#!/usr/bin/env python3
"""Add a build to the OTA list read by the LineageOS Updater app.

Usage: mkota.py <zip> <release-tag> [json]
  zip          the signed ROM zip, exactly as uploaded to the GitHub release
  release-tag  the GitHub release tag, e.g. ril19g-20261223
  json         defaults to ~/gh/SM-T595-LTE/ota/gta2xllte.json

The entry format is the one Updater (LineageOS 24) expects: a JSON list of
{datetime, files[{filename, sha256, size, url, os_patch_level, os_sdk_level}],
type, version}. datetime must equal ro.build.date.utc of the build, so it
is read from the zip's OTA metadata (post-timestamp).
"""
import hashlib, json, os, sys, zipfile

REPO_URL = "https://github.com/thedreamer91/SM-T595-LTE/releases/download"
KEEP = 5  # newest entries kept in the list

def metadata(zpath):
    with zipfile.ZipFile(zpath) as z:
        raw = z.read("META-INF/com/android/metadata").decode()
    meta = dict(line.split("=", 1) for line in raw.splitlines() if "=" in line)
    for key in ("post-timestamp", "post-sdk-level", "post-security-patch-level", "pre-device"):
        if key not in meta:
            sys.exit(f"metadata has no {key}: is this a full OTA zip?")
    if "gta2xllte" not in meta["pre-device"].split(","):
        sys.exit(f"zip is not for gta2xllte (pre-device={meta['pre-device']})")
    return meta

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    zpath, tag = sys.argv[1], sys.argv[2]
    jpath = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser("~/gh/SM-T595-LTE/ota/gta2xllte.json")
    name = os.path.basename(zpath)
    parts = name.split("-")  # lineage-24.0-DATE-UNOFFICIAL-rilXX-gta2xllte.zip
    if len(parts) < 4 or parts[0] != "lineage":
        sys.exit(f"unexpected zip name: {name}")
    meta = metadata(zpath)
    entry = {
        "datetime": int(meta["post-timestamp"]),
        "files": [{
            "filename": name,
            "sha256": sha256(zpath),
            "size": os.path.getsize(zpath),
            "url": f"{REPO_URL}/{tag}/{name}",
            "os_patch_level": meta["post-security-patch-level"],
            "os_sdk_level": int(meta["post-sdk-level"]),
        }],
        "type": parts[3].lower(),
        "version": parts[1],
    }
    builds = []
    if os.path.exists(jpath):
        with open(jpath) as f:
            builds = json.load(f)
    builds = [b for b in builds if b["files"][0]["filename"] != name]
    builds.append(entry)
    builds.sort(key=lambda b: b["datetime"], reverse=True)
    builds = builds[:KEEP]
    os.makedirs(os.path.dirname(jpath), exist_ok=True)
    with open(jpath, "w") as f:
        json.dump(builds, f, indent=2)
        f.write("\n")
    print(json.dumps(entry, indent=2))
    print(f"{jpath}: {len(builds)} build(s)")

if __name__ == "__main__":
    main()
