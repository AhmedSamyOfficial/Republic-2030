from __future__ import annotations

import json
from pathlib import Path
import pycountry

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "nvda-addon" / "data" / "countries.json"

# The first 193 ISO profiles provide a compact offline playable roster.
# Gameplay values are intentionally neutral defaults, not real-world statistics.
records = []
for country in sorted(pycountry.countries, key=lambda item: item.alpha_3)[:193]:
    records.append({
        "iso3": country.alpha_3,
        "name": country.name,
        "summary": "سيناريو دولة قابل للتخصيص في جمهورية 2030.",
        "starting_state": {
            "treasury": 100,
            "stability": 60,
            "legitimacy": 55,
            "food_security": 65,
        },
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({"schema": 1, "profiles": records}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(records)} profiles to {OUT}")
