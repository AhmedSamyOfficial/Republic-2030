#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""Validate the Republic 2030 content pack that ships with the NVDA add-on.

The pack itself (art and audio) lives in the GitHub release, so this script
verifies the files that are in the checkout and reports the rest as missing
rather than failing. The data files are always in the repository and are
checked strictly.

Usage::

    python3 tools/validate_content_pack.py
    python3 tools/validate_content_pack.py --root path/to/content350
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[1] / "nvda" / "addon" / "assets" / "content350"


def load_json(path: Path):
    """Read one JSON document and refuse a file that holds more than one."""
    text = path.read_text(encoding="utf-8")
    decoder = json.JSONDecoder()
    value, end = decoder.raw_decode(text)
    if text[end:].strip():
        raise SystemExit(f"{path.name} holds more than one JSON document; it must hold exactly one")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="the content350 folder")
    arguments = parser.parse_args()
    root: Path = arguments.root
    if not root.is_dir():
        raise SystemExit(f"content folder not found: {root}")

    manifest = load_json(root / "content_manifest.json")
    assert manifest["pack_id"] == "republic-2030-content-350", "unexpected pack id"
    assert manifest["version"] == "350.1", f"unexpected pack version {manifest['version']}"
    assert manifest["files"], "the manifest lists no files"

    checked = 0
    missing = []
    for item in manifest["files"]:
        path = root / item["path"]
        if not path.is_file():
            missing.append(item["path"])
            continue
        size = path.stat().st_size
        assert size == item["bytes"], f"size mismatch: {item['path']} is {size}, manifest says {item['bytes']}"
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest == item["sha256"], f"sha mismatch: {item['path']}"
        checked += 1

    countries = load_json(root / "data" / "country_content_catalog.json")["countries"]
    events = load_json(root / "data" / "event_deck.json")["events"]
    assert len(countries) >= 193, f"country scenarios: {len(countries)}"
    assert len({country["iso3"] for country in countries}) == len(countries), "duplicate country code"
    assert all(len(country["chapters"]) == 12 for country in countries), "a country does not have 12 chapters"
    assert len(events) >= 200, f"events: {len(events)}"
    assert len({event["event_id"] for event in events}) == len(events), "duplicate event id"

    music = sorted((root / "audio" / "music").glob("*.mp3"))
    durations = 0
    if music and shutil.which("ffprobe"):
        for path in music:
            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
                check=True, capture_output=True, text=True,
            )
            duration = float(probe.stdout.strip())
            assert duration >= 150.0, f"track too short: {path.name} ({duration:.1f}s)"
            durations += 1

    print(json.dumps({
        "manifest_files": len(manifest["files"]),
        "files_verified": checked,
        "files_not_in_checkout": len(missing),
        "country_scenarios": len(countries),
        "events": len(events),
        "music_tracks_checked": durations,
        "status": "PASS",
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
