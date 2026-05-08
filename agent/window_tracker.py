import time
import threading
import logging

logger = logging.getLogger(__name__)

class WindowTracker:
    def __init__(self, max_history=5, poll_interval=2):
        self.max_history = max_history
        self.poll_interval = poll_interval
        self.recent_windows = []
        self.is_running = False
        self._thread = None

    def start(self):
        self.is_running = True
        self._thread = threading.Thread(target=self._poll_loop, daemon=True)
        self._thread.start()
        logger.info("[WindowTracker] Started tracking active windows.")

    def stop(self):
        self.is_running = False

    def _poll_loop(self):
        try:
            import pygetwindow as gw
        except ImportError:
            logger.error("[WindowTracker] pygetwindow not installed. Window tracking disabled.")
            return

        while self.is_running:
            try:
                active_window = gw.getActiveWindow()
                if active_window and active_window.title:
                    title = active_window.title.strip()
                    if title and title not in ["", "Program Manager", "Task Switching"]:
                        # If it's already the most recent, don't duplicate
                        if not self.recent_windows or self.recent_windows[0] != title:
                            # Remove if it exists elsewhere to move it to the front
                            if title in self.recent_windows:
                                self.recent_windows.remove(title)
                            
                            self.recent_windows.insert(0, title)
                            self.recent_windows = self.recent_windows[:self.max_history]
            except Exception as e:
                # pygetwindow can sometimes throw random exceptions on Windows depending on the active window
                pass
                
            time.sleep(self.poll_interval)

    def get_recent_windows(self) -> list:
        return self.recent_windows.copy()
