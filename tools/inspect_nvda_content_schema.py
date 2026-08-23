from __future__ import annotations
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "nvda-addon" / "assets" / "content350" / "data"
for filename in ("country_content_catalog.json", "event_deck.json", "content_manifest.json"):
    path = root / filename
    if not path.is_file():
        print(filename, "MISSING")
        continue
    data = json.loads(path.read_text(encoding="utf-8"))
    print(filename, type(data).__name__)
    if isinstance(data, dict):
        print(" keys:", sorted(data.keys()))
        for key, value in data.items():
            if isinstance(value, list):
                print(" list", key, len(value))
            elif isinstance(value, dict):
                print(" dict", key, len(value))
    elif isinstance(data, list):
        print(" list length:", len(data))
    if filename == "country_content_catalog.json":
        items = data.get("countries", []) if isinstance(data, dict) else data
        print(" first country:", json.dumps(items[0], ensure_ascii=False)[:1200])
    if filename == "event_deck.json":
        items = data.get("events", []) if isinstance(data, dict) else data
        print(" first event:", json.dumps(items[0], ensure_ascii=False)[:1200])
