# -*- coding: UTF-8 -*-
"""Standalone accessible Republic 2030 game for NVDA.

The add-on is self-contained: it owns the offline game state, country catalog,
save file and keyboard-driven interaction. It does not require the Android or
Windows application.
"""
from __future__ import annotations

from pathlib import Path

import globalPluginHandler
import scriptHandler
import ui

from audio_manager import AudioManager
from game_engine import DECISIONS, GOVERNMENTS, RepublicGame


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    """Keyboard-driven standalone game surface inside NVDA."""

    _announcements_enabled = True
    _decision_ids = tuple(DECISIONS.keys())
    _decision_index = 0
    _government_index = 0
    _report_index = 0
    _reports = ("economy", "institutions", "diplomacy", "security", "technology", "climate", "media")

    def __init__(self):
        super().__init__()
        addon_root = Path(__file__).resolve().parents[1]
        data_dir = addon_root / "data"
        save_dir = Path.home() / "Republic2030" / "saves"
        self.game = RepublicGame(data_dir=data_dir, save_path=save_dir / "save.json")
        self.audio = AudioManager(addon_root / "assets" / "content350")
        self._music_tracks = {
            "economy": "audio/music/global_market_180s.mp3",
            "institutions": "audio/music/parliament_chamber_180s.mp3",
            "diplomacy": "audio/music/diplomatic_council_180s.mp3",
            "security": "audio/music/war_command_180s.mp3",
            "technology": "audio/music/technology_lab_180s.mp3",
            "climate": "audio/music/climate_resilience_180s.mp3",
            "media": "audio/music/opposition_media_180s.mp3",
        }
        self._selected_event_id = None
        self._announce("جمهوری 2030 آماده است. برای بدء لعبة جديدة اضغط NVDA+Shift+N.")

    def terminate(self):
        if self.audio:
            self.audio.close()
        self.game = None
        super().terminate()

    def _announce(self, text: str):
        if self._announcements_enabled:
            ui.message(text)

    @scriptHandler.script(
        description="Start a new standalone Republic 2030 game",
        category="Republic 2030",
        gesture="kb:NVDA+shift+n",
    )
    def script_newGame(self, gesture):
        self._announce(self.game.start("EGY"))

    @scriptHandler.script(
        description="Announce current Republic 2030 status",
        category="Republic 2030",
        gesture="kb:NVDA+shift+r",
    )
    def script_announceStatus(self, gesture):
        self._announce(self.game.summary())

    @scriptHandler.script(
        description="Select the next government system",
        category="Republic 2030",
        gesture="kb:NVDA+shift+g",
    )
    def script_nextGovernment(self, gesture):
        names = tuple(GOVERNMENTS.keys())
        government = names[self._government_index]
        self._government_index = (self._government_index + 1) % len(names)
        self._announce(f"نظام الحكم المحدد: {government}. الدستور: {GOVERNMENTS[government]}")

    @scriptHandler.script(
        description="Apply the selected government system",
        category="Republic 2030",
        gesture="kb:NVDA+shift+h",
    )
    def script_applyGovernment(self, gesture):
        names = tuple(GOVERNMENTS.keys())
        government = names[(self._government_index - 1) % len(names)]
        self._announce(self.game.set_government(government))

    @scriptHandler.script(
        description="Play the music for the next Republic 2030 section",
        category="Republic 2030",
        gesture="kb:NVDA+shift+o",
    )
    def script_playSectionMusic(self, gesture):
        section = self._reports[self._report_index]
        track = self._music_tracks[section]
        if self.audio.play_music(track):
            self._announce(f"تشغيل موسيقى قسم {section}")
        else:
            self._announce("تعذر تشغيل المقطع الصوتي في هذا النظام")

    @scriptHandler.script(
        description="Stop Republic 2030 music",
        category="Republic 2030",
        gesture="kb:NVDA+shift+x",
    )
    def script_stopMusic(self, gesture):
        self.audio.stop_music()
        self._announce("تم إيقاف الموسيقى")

    @scriptHandler.script(
        description="Announce the next Republic 2030 report",
        category="Republic 2030",
        gesture="kb:NVDA+shift+p",
    )
    def script_nextReport(self, gesture):
        section = self._reports[self._report_index]
        self._report_index = (self._report_index + 1) % len(self._reports)
        self._announce(self.game.report(section))

    @scriptHandler.script(
        description="Conduct a food trade contract",
        category="Republic 2030",
        gesture="kb:NVDA+shift+w",
    )
    def script_trade(self, gesture):
        self._announce(self.game.conduct_trade("قمح"))

    @scriptHandler.script(
        description="Open a parliamentary session",
        category="Republic 2030",
        gesture="kb:NVDA+shift+q",
    )
    def script_parliament(self, gesture):
        self._announce(self.game.parliamentary_session(True))

    @scriptHandler.script(
        description="Fund a research project",
        category="Republic 2030",
        gesture="kb:NVDA+shift+y",
    )
    def script_research(self, gesture):
        self._announce(self.game.research_project())

    @scriptHandler.script(
        description="Run a preventive intelligence review",
        category="Republic 2030",
        gesture="kb:NVDA+shift+i",
    )
    def script_intelligence(self, gesture):
        self._announce(self.game.intelligence_review())

    @scriptHandler.script(
        description="Select the next strategic decision",
        category="Republic 2030",
        gesture="kb:NVDA+shift+d",
    )
    def script_nextDecision(self, gesture):
        decision_id = self._decision_ids[self._decision_index]
        self._decision_index = (self._decision_index + 1) % len(self._decision_ids)
        self._announce(f"القرار المحدد: {DECISIONS[decision_id]['label']}")

    @scriptHandler.script(
        description="Execute the selected strategic decision",
        category="Republic 2030",
        gesture="kb:NVDA+shift+e",
    )
    def script_executeDecision(self, gesture):
        decision_id = self._decision_ids[(self._decision_index - 1) % len(self._decision_ids)]
        self._announce(self.game.apply_decision(decision_id))

    @scriptHandler.script(
        description="Advance the Republic 2030 turn",
        category="Republic 2030",
        gesture="kb:NVDA+shift+t",
    )
    def script_advanceTurn(self, gesture):
        self._announce(f"تم الانتقال إلى دورة جديدة. {self.game.advance_turn()}")

    @scriptHandler.script(
        description="Announce the next available crisis event",
        category="Republic 2030",
        gesture="kb:NVDA+shift+v",
    )
    def script_nextEvent(self, gesture):
        events = self.game.available_events()
        if not events:
            self._selected_event_id = None
            self._announce("لا توجد أحداث جديدة حالياً")
            return
        event = events[0]
        self._selected_event_id = event["event_id"]
        choices = "؛ ".join(f"{index + 1}: {choice['label']}" for index, choice in enumerate(event["choices"]))
        self._announce(f"حدث: {event['title']}. {event['body']} الاختيارات: {choices}")

    @scriptHandler.script(
        description="Choose the first option of the selected crisis event",
        category="Republic 2030",
        gesture="kb:NVDA+shift+c",
    )
    def script_chooseEvent(self, gesture):
        if not self._selected_event_id:
            self._announce("اعرض حدثاً أولاً باستخدام NVDA+Shift+V")
            return
        event = next(item for item in self.game.available_events() if item["event_id"] == self._selected_event_id)
        self._announce(self.game.choose_event(self._selected_event_id, event["choices"][0]["id"]))
        self._selected_event_id = None

    @scriptHandler.script(
        description="Save standalone Republic 2030 game",
        category="Republic 2030",
        gesture="kb:NVDA+shift+s",
    )
    def script_saveGame(self, gesture):
        self._announce(self.game.save())

    @scriptHandler.script(
        description="Load standalone Republic 2030 game",
        category="Republic 2030",
        gesture="kb:NVDA+shift+l",
    )
    def script_loadGame(self, gesture):
        self._announce(self.game.load())

    @scriptHandler.script(
        description="Toggle Republic 2030 announcements",
        category="Republic 2030",
        gesture="kb:NVDA+shift+a",
    )
    def script_toggleAnnouncements(self, gesture):
        self._announcements_enabled = not self._announcements_enabled
        state = "مفعلة" if self._announcements_enabled else "متوقفة"
        ui.message("إعلانات جمهورية 2030 " + state)
