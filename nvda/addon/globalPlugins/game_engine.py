# -*- coding: UTF-8 -*-
"""Standalone offline Republic 2030 simulation engine for NVDA."""
from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

DEFAULT_STATE = {
    "schema": 2,
    "turn": 1,
    "country_iso3": "EGY",
    "government": "جمهورية",
    "constitution": "دستور مدني",
    "treasury": 100,
    "stability": 60,
    "legitimacy": 55,
    "food_security": 65,
    "public_trust": 55,
    "inflation": 8,
    "unemployment": 12,
    "media_freedom": 50,
    "research": 20,
    "intelligence": 25,
    "defense_readiness": 35,
    "climate_resilience": 40,
    "trade_balance": 0,
    "ministries": {"finance": 60, "health": 55, "education": 52, "interior": 58},
    "relations": {},
    "organizations": [],
    "seen_events": [],
    "log": [],
}

GOVERNMENTS = {
    "جمهورية": "دستور مدني",
    "ملكية دستورية": "دستور ملكي برلماني",
    "اشتراكية": "دستور اجتماعي",
    "شيوعية": "دستور مجلسي",
    "عسكرية انتقالية": "إعلان دستوري انتقالي",
}

DECISIONS = {
    "protect_food_reserve": {"label": "حماية مخزون الغذاء", "effect": {"treasury": -12, "food_security": 8, "legitimacy": 2}},
    "emergency_austerity": {"label": "تقشف طارئ", "effect": {"treasury": 18, "stability": -8, "legitimacy": -5, "public_trust": -4}},
    "regional_guarantees": {"label": "طلب ضمانات إقليمية", "effect": {"treasury": -6, "legitimacy": 3, "relations_delta": 4}},
    "public_health": {"label": "حزمة صحة عامة", "effect": {"treasury": -10, "stability": 3, "public_trust": 5}},
    "education_investment": {"label": "استثمار في التعليم", "effect": {"treasury": -14, "research": 8, "public_trust": 3}},
    "climate_adaptation": {"label": "خطة التكيف المناخي", "effect": {"treasury": -15, "climate_resilience": 10, "food_security": 3}},
    "media_transparency": {"label": "نشر البيانات الحكومية", "effect": {"media_freedom": 8, "legitimacy": 4, "public_trust": 4}},
}

EVENTS = [
    {"event_id": "bread_price_shock", "title": "صدمة في أسعار الخبز", "body": "ارتفعت كلفة الإمداد، ويطالب البرلمان بخطة حماية اجتماعية.", "choices": [{"id": "subsidize", "label": "توسيع الدعم المؤقت", "effect": {"treasury": -10, "stability": 5}}, {"id": "communicate", "label": "إعلان خطة تقشف شفافة", "effect": {"stability": -2, "legitimacy": 3, "media_freedom": 3}}]},
    {"event_id": "parliament_inquiry", "title": "جلسة مساءلة برلمانية", "body": "تطلب المعارضة نشر تقرير الإنفاق ومؤشرات الشرعية.", "choices": [{"id": "publish", "label": "نشر التقرير كاملاً", "effect": {"legitimacy": 5, "public_trust": 3}}, {"id": "delay", "label": "تأجيل النشر", "effect": {"legitimacy": -6, "stability": -2}}]},
    {"event_id": "drought_alert", "title": "إنذار جفاف إقليمي", "body": "تراجع الهطول يضغط على الزراعة والمياه والطاقة.", "choices": [{"id": "adapt", "label": "تمويل التكيف وإدارة المياه", "effect": {"treasury": -12, "climate_resilience": 8, "food_security": 4}}, {"id": "ration", "label": "تقنين الاستهلاك", "effect": {"stability": -4, "food_security": 2, "treasury": 4}}]},
    {"event_id": "coalition_vote", "title": "تصويت ائتلاف حكومي", "body": "يحتاج مشروع الميزانية إلى دعم كتلة مترددة.", "choices": [{"id": "negotiate", "label": "التفاوض على برنامج مشترك", "effect": {"legitimacy": 3, "stability": 3, "treasury": -5}}, {"id": "force", "label": "فرض التصويت السريع", "effect": {"legitimacy": -5, "stability": -3}}]},
]


def clamp(value: int, low: int = 0, high: int = 100) -> int:
    return max(low, min(high, int(value)))


class RepublicGame:
    def __init__(self, data_dir: Path, save_path: Path):
        self.data_dir = Path(data_dir)
        self.save_path = Path(save_path)
        self.profiles = self._load_profiles()
        self.events = self._load_events()
        self.state = deepcopy(DEFAULT_STATE)

    def _load_profiles(self) -> list[dict]:
        candidates = [
            self.data_dir.parent / "assets" / "content350" / "data" / "country_content_catalog.json",
            self.data_dir / "countries.json",
        ]
        for path in candidates:
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if path.name == "country_content_catalog.json":
                    return data.get("countries", []) if isinstance(data.get("countries", []), list) else []
                profiles = data.get("profiles", [])
                if isinstance(profiles, list) and profiles:
                    return profiles
            except (OSError, ValueError):
                continue
        return []

    def _load_events(self) -> list[dict]:
        path = self.data_dir.parent / "assets" / "content350" / "data" / "event_deck.json"
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
            loaded = []
            for event in raw.get("events", []):
                choices = []
                for choice in event.get("choices", []):
                    choices.append({
                        "id": choice.get("id", "choice"),
                        "label": choice.get("label", "اختيار"),
                        "effect": choice.get("effects", {}),
                    })
                loaded.append({
                    "event_id": event.get("event_id", "event"),
                    "title": event.get("title", "حدث"),
                    "body": event.get("premise", "حدث جديد"),
                    "choices": choices,
                })
            return loaded or EVENTS
        except (OSError, ValueError, TypeError):
            return EVENTS

    def start(self, iso3: str = "EGY", government: str = "جمهورية") -> str:
        profile = next((p for p in self.profiles if p.get("iso3") == iso3.upper().strip()), None)
        if profile is None:
            return "الدولة غير موجودة في الكتالوج المحلي"
        self.state = deepcopy(DEFAULT_STATE)
        self.state["country_iso3"] = profile["iso3"]
        self.state.update(deepcopy(profile.get("starting_state", {})))
        self.set_government(government, announce=False)
        display_name = profile.get("display_name_ar") or profile.get("name") or profile.get("iso3")
        self._record(f"بدأت اللعبة في {display_name}")
        return self.dashboard()

    def set_government(self, government: str, announce: bool = True) -> str:
        if government not in GOVERNMENTS:
            return "نظام الحكم غير متاح"
        self.state["government"] = government
        self.state["constitution"] = GOVERNMENTS[government]
        if announce:
            self._record(f"تم اختيار نظام الحكم: {government}")
            return f"نظام الحكم {government}. الدستور: {self.state['constitution']}"
        return ""

    def dashboard(self) -> str:
        return (f"الدورة {self.state['turn']}. الدولة {self.state['country_iso3']}. "
                f"الحكم {self.state['government']}. الدستور {self.state['constitution']}. "
                f"الخزانة {self.state['treasury']}. الاستقرار {self.state['stability']}%. "
                f"الشرعية {self.state['legitimacy']}%. الثقة {self.state['public_trust']}%. "
                f"الأمن الغذائي {self.state['food_security']}%. التضخم {self.state['inflation']}%.")

    def summary(self) -> str:
        return self.dashboard()

    def report(self, section: str) -> str:
        reports = {
            "economy": f"الاقتصاد: الخزانة {self.state['treasury']}، التضخم {self.state['inflation']}%، البطالة {self.state['unemployment']}%، الميزان التجاري {self.state['trade_balance']}.",
            "institutions": f"المؤسسات: الشرعية {self.state['legitimacy']}%، الثقة {self.state['public_trust']}%، الوزارات {self.state['ministries']}.",
            "diplomacy": f"الدبلوماسية: عدد المنظمات {len(self.state['organizations'])}، العلاقات المسجلة {len(self.state['relations'])}.",
            "security": f"الأمن: الجاهزية الدفاعية {self.state['defense_readiness']}%، الاستخبارات {self.state['intelligence']}%.",
            "technology": f"التكنولوجيا: البحث العلمي {self.state['research']}%.",
            "climate": f"المناخ: القدرة على التكيف {self.state['climate_resilience']}%، الأمن الغذائي {self.state['food_security']}%.",
            "media": f"الإعلام والرأي العام: حرية الإعلام {self.state['media_freedom']}%، الثقة العامة {self.state['public_trust']}%.",
        }
        return reports.get(section, "القسم غير معروف")

    def apply_decision(self, decision_id: str) -> str:
        decision = DECISIONS.get(decision_id)
        if decision is None:
            return "القرار غير معروف"
        for key, amount in decision["effect"].items():
            if key == "relations_delta":
                self.state["relations"]["regional"] = clamp(self.state["relations"].get("regional", 0) + amount)
                continue
            if key in self.state and isinstance(self.state[key], (int, float)):
                self.state[key] = max(0, self.state[key] + amount) if key == "treasury" else clamp(self.state[key] + amount)
        self._record(f"قرار: {decision['label']}")
        return f"تم تنفيذ {decision['label']}. {self.dashboard()}"

    def conduct_trade(self, resource: str = "قمح") -> str:
        cost = 8 if resource == "قمح" else 5
        self.state["treasury"] = max(0, self.state["treasury"] - cost)
        self.state["food_security"] = clamp(self.state["food_security"] + (7 if resource == "قمح" else 2))
        self.state["trade_balance"] -= cost
        self._record(f"عقد تجاري للموارد: {resource}")
        return f"تم توقيع عقد تجارة {resource}. {self.report('economy')}"

    def join_organization(self, name: str = "منظمة إقليمية") -> str:
        if name not in self.state["organizations"]:
            self.state["organizations"].append(name)
            self.state["legitimacy"] = clamp(self.state["legitimacy"] + 2)
        return f"العضوية الحالية: {', '.join(self.state['organizations'])}"

    def parliamentary_session(self, support: bool = True) -> str:
        delta = 4 if support else -6
        self.state["legitimacy"] = clamp(self.state["legitimacy"] + delta)
        self.state["stability"] = clamp(self.state["stability"] + (2 if support else -3))
        result = "مرر البرلمان البرنامج" if support else "رفض البرلمان البرنامج"
        self._record(result)
        return f"{result}. {self.report('institutions')}"

    def research_project(self) -> str:
        self.state["treasury"] = max(0, self.state["treasury"] - 10)
        self.state["research"] = clamp(self.state["research"] + 7)
        return f"تم تمويل مشروع بحثي. {self.report('technology')}"

    def intelligence_review(self) -> str:
        self.state["intelligence"] = clamp(self.state["intelligence"] + 5)
        return f"اكتمل التحليل الاستخباراتي الوقائي. {self.report('security')}"

    def available_events(self) -> list[dict]:
        return [e for e in self.events if e["event_id"] not in set(self.state.get("seen_events", []))]

    def choose_event(self, event_id: str, choice_id: str) -> str:
        event = next((e for e in self.events if e["event_id"] == event_id), None)
        choice = next((c for c in (event or {}).get("choices", []) if c["id"] == choice_id), None)
        if not event or not choice:
            return "الحدث أو الاختيار غير معروف"
        for key, amount in choice["effect"].items():
            if key in self.state and isinstance(self.state[key], (int, float)):
                self.state[key] = max(0, self.state[key] + amount) if key == "treasury" else clamp(self.state[key] + amount)
        self.state.setdefault("seen_events", []).append(event_id)
        self._record(f"حدث: {event['title']} / {choice['label']}")
        return f"تم اختيار {choice['label']}. {self.dashboard()}"

    def advance_turn(self) -> str:
        self.state["turn"] += 1
        self.state["treasury"] = max(0, self.state["treasury"] + 5 - (self.state["inflation"] // 4))
        if self.state["food_security"] < 40:
            self.state["stability"] = clamp(self.state["stability"] - 3)
        self.state["legitimacy"] = clamp(self.state["legitimacy"] + (1 if self.state["stability"] >= 60 else -1))
        return f"تم الانتقال إلى الدورة {self.state['turn']}. {self.dashboard()}"

    def save(self) -> str:
        self.save_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.save_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.save_path)
        return "تم حفظ اللعبة"

    def load(self) -> str:
        try:
            candidate = json.loads(self.save_path.read_text(encoding="utf-8"))
            if not isinstance(candidate, dict) or candidate.get("schema", 1) > 2:
                return "ملف الحفظ غير صالح أو أحدث من هذا الإصدار"
            merged = deepcopy(DEFAULT_STATE)
            merged.update(candidate)
            self.state = merged
            return f"تم تحميل اللعبة. {self.dashboard()}"
        except (OSError, ValueError):
            return "لا يوجد ملف حفظ صالح"

    def _record(self, entry: str) -> None:
        self.state.setdefault("log", []).append(f"الدورة {self.state['turn']}: {entry}")
        self.state["log"] = self.state["log"][-50:]
