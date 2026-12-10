"""Refresh Passenger's stable portable releases in the public catalog using gh."""

import json
import re
import subprocess
from pathlib import Path


CATALOG = Path(__file__).resolve().parents[1] / "catalog.json"
TARGETS = {
    "win": ("Passenger-windows-{}-portable.zip", "Passenger/Passenger.exe"),
    "mac": ("Passenger-macos-{}.zip", "Passenger/Passenger.app/Contents/MacOS/Passenger"),
    "lin": ("Passenger-linux-{}.tar.gz", "passenger/passenger"),
}


def build_versions(pages):
    versions = []
    for page in pages:
        for release in page:
            tag = re.fullmatch(r"v(\d+\.\d+\.\d+)", release["tag_name"])
            if not tag or release["draft"] or release["prerelease"]:
                continue
            assets = {
                asset["name"]: asset["browser_download_url"]
                for asset in release["assets"]
                if asset["state"] == "uploaded"
            }
            targets = {}
            for os, (pattern, launch) in TARGETS.items():
                for arch in ("x64", "arm64"):
                    url = assets.get(pattern.format(arch))
                    if url:
                        targets.setdefault(os, {})[arch] = {"url": url, "launch": launch}
            if targets:
                # Older hubs still require a packages array to read the rest of the catalog.
                versions.append({"version": tag[1], "channel": "Release", "packages": [], "packageTargets": targets})
    if not versions:
        raise ValueError("No compatible Passenger releases found; catalog not changed.")
    return sorted(versions, key=lambda v: tuple(map(int, v["version"].split("."))), reverse=True)


def main():
    response = subprocess.check_output(
        ["gh", "api", "--paginate", "--slurp", "repos/Zaneris/passenger/releases?per_page=100"]
    )
    versions = build_versions(json.loads(response))
    catalog = json.loads(CATALOG.read_bytes())
    passenger, = (app for app in catalog["apps"] if app["id"] == "zaneris.passenger")
    passenger["versions"] = versions
    content = (json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode()
    if CATALOG.read_bytes() != content:
        CATALOG.write_bytes(content)
    print(", ".join(f"{key}: {sum(key in v['packageTargets'] for v in versions)}" for key in TARGETS))


if __name__ == "__main__":
    main()
