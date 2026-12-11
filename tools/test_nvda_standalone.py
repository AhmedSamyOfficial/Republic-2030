from pathlib import Path
import json
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "nvda" / "addon" / "globalPlugins"))
from game_engine import RepublicGame  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    game = RepublicGame(ROOT / "nvda" / "addon" / "data", Path(tmp) / "save.json")
    assert len(game.profiles) == 194
    assert len(game.events) == 240
    assert "الدورة 1" in game.start(game.profiles[0]["iso3"])
    assert "تم تنفيذ" in game.apply_decision("protect_food_reserve")
    assert game.state["food_security"] == 73
    assert game.state["treasury"] == 88
    events = game.available_events()
    assert events
    event = events[0]
    assert game.choose_event(event["event_id"], event["choices"][0]["id"]).startswith("تم اختيار")
    assert game.save() == "تم حفظ اللعبة"
    saved = json.loads((Path(tmp) / "save.json").read_text(encoding="utf-8"))
    assert saved["country_iso3"] == game.state["country_iso3"]
    game.state["treasury"] = 0
    assert "تم تحميل اللعبة" in game.load()
print("NVDA standalone engine test: PASS")
