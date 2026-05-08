import time
import logging
from pynput import mouse, keyboard

logger = logging.getLogger(__name__)

class IdleDetector:
    def __init__(self, config):
        self.idle_threshold = config.get("agent", "idle_threshold_seconds", 30)
        self.last_activity_time = time.time()
        self.idle_start_time = None
        self.was_idle = False

        # Start listening to mouse and keyboard
        self.mouse_listener = mouse.Listener(on_move=self._on_activity,
                                             on_click=self._on_activity)
        self.keyboard_listener = keyboard.Listener(on_press=self._on_activity)
        self.mouse_listener.start()
        self.keyboard_listener.start()

    def _on_activity(self, *args):
        """Called automatically on any mouse or keyboard event"""
        self.last_activity_time = time.time()

    def get_idle_minutes(self) -> int:
        if self.idle_start_time is None:
            return 0
        return round((time.time() - self.idle_start_time) / 60)

    def check_idle(self) -> str:
        idle_seconds = time.time() - self.last_activity_time

        if idle_seconds > self.idle_threshold:
            if not self.was_idle:
                self.was_idle = True
                self.idle_start_time = time.time()
                logger.info(f"[Idle] User went idle...")
            return "idle"
        else:
            if self.was_idle:
                minutes_away = self.get_idle_minutes()
                self.was_idle = False
                logger.info(f"[Idle] User returned after {minutes_away} minute(s)")
                return "return"
            return "active"