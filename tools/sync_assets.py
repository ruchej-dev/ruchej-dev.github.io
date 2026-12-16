#!/usr/bin/env python3
"""Refreshes page images from the active project checkouts listed in projects.json.

Run from anywhere:
    python3 tools/sync_assets.py

The script only reads the source projects and writes inside this repository's assets/ tree.
It prints each source project's version, current commit and dirty state so the agent knows what
it is looking at before updating the page copy.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    raise SystemExit("Pillow is required: pip install pillow")

ROOT = Path(__file__).resolve().parent.parent


def version_of(project_dir: Path, version_file: str) -> str:
    path = project_dir / version_file
    if not path.exists():
        return "version file missing"
    text = path.read_text(encoding="utf-8")
    if version_file.endswith(".properties"):
        match = re.search(r"^versionName=(.+)$", text, re.MULTILINE)
        return match.group(1).strip() if match else "unknown"
    package = re.search(r"^\[package\](.*?)(?=^\[|\Z)", text, re.MULTILINE | re.DOTALL)
    block = package.group(1) if package else text
    match = re.search(r'^version\s*=\s*"([^"]+)"', block, re.MULTILINE)
    return match.group(1) if match else "unknown"


def git_summary(project_dir: Path) -> str:
    def git(*args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(project_dir), *args],
            check=False,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip() if result.returncode == 0 else ""

    commit = git("rev-parse", "--short", "HEAD") or "no git"
    branch = git("rev-parse", "--abbrev-ref", "HEAD") or "?"
    dirty_lines = [line for line in git("status", "--porcelain").splitlines() if line.strip()]
    dirty = f", {len(dirty_lines)} dirty" if dirty_lines else ""
    return f"{branch}@{commit}{dirty}"


def convert(source: Path, destination: Path, max_width: int, fmt: str | None) -> tuple[int, int]:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        image = image.copy()
        if fmt == "jpeg" or destination.suffix.lower() in {".jpg", ".jpeg"}:
            if image.mode in ("RGBA", "LA", "P"):
                image = image.convert("RGBA")
                background = Image.new("RGB", image.size, (255, 255, 255))
                background.paste(image, mask=image.getchannel("A"))
                image = background
            else:
                image = image.convert("RGB")
        elif image.mode == "P":
            image = image.convert("RGBA")
        if image.width > max_width:
            height = round(image.height * max_width / image.width)
            image = image.resize((max_width, height), Image.LANCZOS)
        target_format = "JPEG" if destination.suffix.lower() in {".jpg", ".jpeg"} else "PNG"
        if target_format == "JPEG":
            image.save(destination, "JPEG", quality=84, optimize=True, progressive=True)
        else:
            image.save(destination, "PNG", optimize=True)
        return image.size


def main() -> int:
    config = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    failures: list[str] = []
    for project in config["projects"]:
        project_dir = (ROOT / project["local"]).resolve()
        print(f"== {project['id']}: {project_dir}")
        if not project_dir.exists():
            failures.append(f"{project['id']}: source checkout missing at {project_dir}")
            print("   MISSING checkout")
            continue
        print(
            f"   version={version_of(project_dir, project['versionFile'])} · {git_summary(project_dir)}"
        )
        for asset in project["assets"]:
            source = project_dir / asset["src"]
            destination = ROOT / asset["dst"]
            if not source.exists():
                if asset.get("optionalSource") and destination.exists():
                    print(f"   keep  {asset['dst']} (optional source {asset['src']} missing)")
                    continue
                failures.append(f"{project['id']}: missing source {source}")
                print(f"   MISS  {source}")
                continue
            size = convert(source, destination, int(asset["width"]), asset.get("format"))
            print(f"   sync  {asset['dst']} <- {asset['src']} {size[0]}×{size[1]}")
    if failures:
        print("\nFailures:", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1
    print("\nAssets are up to date. Now review the source README/CHANGELOG/status files and update")
    print("index.html and README.md; then run: python3 tools/check_site.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
