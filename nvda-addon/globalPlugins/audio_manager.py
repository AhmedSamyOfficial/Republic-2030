# -*- coding: UTF-8 -*-
"""Small Windows-native audio bridge for the standalone NVDA game."""
from __future__ import annotations

import ctypes
from pathlib import Path


class AudioManager:
    def __init__(self, asset_root: Path):
        self.asset_root = Path(asset_root).resolve()
        self._alias = "republic2030_music"
        self._mci = None
        try:
            self._mci = ctypes.windll.winmm.mciSendStringW
            self._mci.argtypes = [ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint, ctypes.c_void_p]
            self._mci.restype = ctypes.c_uint
        except (AttributeError, OSError):
            self._mci = None

    def _safe_path(self, relative_path: str) -> Path | None:
        candidate = (self.asset_root / relative_path).resolve()
        try:
            candidate.relative_to(self.asset_root)
        except ValueError:
            return None
        return candidate if candidate.is_file() else None

    def play_music(self, relative_path: str, repeat: bool = True) -> bool:
        path = self._safe_path(relative_path)
        if path is None or self._mci is None:
            return False
        self.stop_music()
        command = f'open "{path}" type mpegvideo alias {self._alias}'
        if self._mci(command, None, 0, None) != 0:
            return False
        repeat_command = " repeat" if repeat else ""
        return self._mci(f"play {self._alias}{repeat_command}", None, 0, None) == 0

    def stop_music(self) -> None:
        if self._mci is None:
            return
        self._mci(f"stop {self._alias}", None, 0, None)
        self._mci(f"close {self._alias}", None, 0, None)

    def close(self) -> None:
        self.stop_music()
