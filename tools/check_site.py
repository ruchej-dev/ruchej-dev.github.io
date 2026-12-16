#!/usr/bin/env python3
"""Validates the static profile page: local assets, required sections, alt text and links."""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent


class Inspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str, str]] = []
        self.images: list[dict[str, str]] = []
        self.ids: set[str] = set()
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "img":
            self.images.append(values)
        for attr in ("href", "src"):
            if values.get(attr):
                self.links.append((tag, attr, values[attr]))

    def handle_data(self, data: str) -> None:
        self._text.append(data)

    @property
    def text(self) -> str:
        return " ".join(self._text)


def local_path(value: str) -> str:
    return urlsplit(value).path


def main() -> int:
    index = ROOT / "index.html"
    if not index.exists():
        print("index.html is missing", file=sys.stderr)
        return 1
    html = index.read_text(encoding="utf-8")
    parser = Inspector()
    parser.feed(html)

    errors: list[str] = []
    for tag, attr, value in parser.links:
        if value.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:")):
            continue
        target = ROOT / local_path(value).lstrip("/")
        if not target.exists():
            errors.append(f"missing local {tag} {attr}: {value}")
    for image in parser.images:
        if not image.get("src"):
            errors.append("image without src")
            continue
        if not image.get("alt"):
            errors.append(f"image without alt: {image['src']}")
        if image.get("src", "").startswith(("http://", "https://")):
            errors.append(f"external image in page: {image['src']}")

    for required_id in ("top", "stopokhod", "projects", "photocat", "z3l", "how", "support"):
        if required_id not in parser.ids:
            errors.append(f"missing section id={required_id}")
    for phrase in (
        "Stopokhod",
        "photocat",
        "Z3L",
        "local-first",
        "no telemetry",
        "Kalman/RTS",
    ):
        if phrase.lower() not in parser.text.lower():
            errors.append(f"missing required content: {phrase}")

    css = ROOT / "assets" / "site.css"
    if not css.exists():
        errors.append("assets/site.css is missing")
    else:
        if "prefers-color-scheme: dark" not in css.read_text(encoding="utf-8"):
            errors.append("site.css has no dark theme")

    for stray in ROOT.glob("*.html"):
        if stray.name != "index.html":
            errors.append(f"unexpected extra html file: {stray.name}")

    if errors:
        print("Site check failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(
        f"Site check OK: {len(parser.links)} links, {len(parser.images)} images, "
        f"sections={', '.join(sorted(parser.ids))}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
