import time
import threading
import logging
import customtkinter as ctk
import pystray
from PIL import Image, ImageDraw
import sys
import os

from agent.config_loader import Config
from agent.watcher import Watcher
from agent.git_context import GitContext
from agent.idle import IdleDetector
from agent.window_tracker import WindowTracker
from agent.snapshot import SnapshotBuilder
from agent.briefer import Briefer
from agent.notifier import BriefingWindow

# Setup standard logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("agent.log", mode='a')
    ]
)
logger = logging.getLogger("main")

class AgentApp:
    def __init__(self):
        self.config = Config()
        
        # Setup CTK
        ctk.set_appearance_mode(self.config.get("ui", "theme", "dark"))
        ctk.set_default_color_theme("blue")
        
        # Main hidden window to host the mainloop
        self.root = ctk.CTk()
        self.root.withdraw() # Hide the main window
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        
        # Briefing modal
        self.modal = BriefingWindow(self.root)
        
        self.is_running = True
        self.is_paused = False
        self.current_mode = "work" # Can be "work" or "global"
        
        # Agent modules
        self.watcher = Watcher(self.config, path=".")
        self.git = GitContext(repo_path=".")
        self.idle = IdleDetector(self.config)
        self.window_tracker = WindowTracker(max_history=5, poll_interval=2)
        self.snapshot_builder = SnapshotBuilder(self.watcher, self.git, self.idle, self.window_tracker)
        self.briefer = Briefer(self.config)
        
        # Threads
        self.agent_thread = threading.Thread(target=self.agent_loop, daemon=True)
        self.tray_thread = threading.Thread(target=self.setup_tray, daemon=True)

    def create_tray_image(self):
        # Create a simple generic icon image
        image = Image.new('RGB', (64, 64), color=(30, 30, 46))
        dc = ImageDraw.Draw(image)
        # Green dot for work mode, Blue dot for global mode
        color = (166, 227, 161) if self.current_mode == "work" else (137, 180, 250)
        dc.ellipse((16, 16, 48, 48), fill=color)
        return image

    def update_tray_icon(self):
        if hasattr(self, 'icon'):
            self.icon.icon = self.create_tray_image()

    def setup_tray(self):
        image = self.create_tray_image()
        menu = pystray.Menu(
            pystray.MenuItem('Mode: Work (Code only)', self.set_work_mode, radio=True, checked=lambda item: self.current_mode == "work"),
            pystray.MenuItem('Mode: Global (All Windows)', self.set_global_mode, radio=True, checked=lambda item: self.current_mode == "global"),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem('Pause/Resume', self.toggle_pause),
            pystray.MenuItem('Quit', self.quit_app_from_tray)
        )
        self.icon = pystray.Icon("ContextAgent", image, "Context Resurrection Agent", menu)
        self.icon.run()

    def set_work_mode(self, icon, item):
        self.current_mode = "work"
        logger.info("Switched to Work Mode (Strict Privacy).")
        self.update_tray_icon()

    def set_global_mode(self, icon, item):
        self.current_mode = "global"
        logger.info("Switched to Global Mode (Window Tracking).")
        self.update_tray_icon()

    def toggle_pause(self, icon, item):
        self.is_paused = not self.is_paused
        status = "Paused" if self.is_paused else "Running"
        logger.info(f"Agent state changed to: {status}")

    def quit_app_from_tray(self, icon, item):
        self.icon.stop()
        self.quit_app()

    def quit_app(self):
        logger.info("Shutting down...")
        self.is_running = False
        self.watcher.stop()
        self.window_tracker.stop()
        self.root.quit()

    def show_briefing_on_ui_thread(self, briefing, snapshot):
        self.modal.show_briefing(briefing, snapshot)

    def generate_and_show(self, snapshot):
        logger.info(f"[Agent] Return detected — generating briefing for mode '{self.current_mode}'...")
        briefing = self.briefer.generate_briefing(snapshot)
        self.root.after(0, self.show_briefing_on_ui_thread, briefing, snapshot)

    def agent_loop(self):
        self.watcher.start()
        self.window_tracker.start()
        logger.info("[Agent] Monitoring your work in background.")
        
        idle_message_shown = False
        
        while self.is_running:
            time.sleep(1)
            
            if self.is_paused:
                continue

            state = self.idle.check_idle()

            if state == "idle":
                if not idle_message_shown:
                    logger.info("[Agent] User went idle...")
                    idle_message_shown = True

            elif state == "return":
                idle_message_shown = False
                snapshot = self.snapshot_builder.build_snapshot(mode=self.current_mode)
                
                # Spawn a worker thread to hit the API
                threading.Thread(target=self.generate_and_show, args=(snapshot,), daemon=True).start()

    def start(self):
        # Start background threads
        self.agent_thread.start()
        self.tray_thread.start()
        
        # Start UI mainloop
        self.root.mainloop()

if __name__ == "__main__":
    app = AgentApp()
    app.start()