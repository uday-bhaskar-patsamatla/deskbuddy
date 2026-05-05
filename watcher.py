"""Observe macOS unlock events and notify a callback."""

from __future__ import annotations

from typing import Callable

from AppKit import NSWorkspace
from Foundation import NSObject, NSNotificationCenter


class SystemUnlockObserver(NSObject):
    """Listens for screen unlock notifications and triggers a callback."""

    def initWithCallback_(self, callback: Callable[[], None]):  # noqa: N802
        self = super().init()
        if self is None:
            return None

        self._callback = callback
        center = NSWorkspace.sharedWorkspace().notificationCenter()
        center.addObserver_selector_name_object_(
            self,
            "handleScreenUnlock:",
            "com.apple.screenIsUnlocked",
            None,
        )
        return self

    def handleScreenUnlock_(self, notification):  # noqa: N802
        _ = notification
        if callable(self._callback):
            self._callback()

    def stop_observing(self) -> None:
        center = NSWorkspace.sharedWorkspace().notificationCenter()
        center.removeObserver_(self)
