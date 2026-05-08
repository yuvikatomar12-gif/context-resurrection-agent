import os
import time
import logging
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logger = logging.getLogger(__name__)

class FileChangeHandler(FileSystemEventHandler):
    def __init__(self, watched_extensions, max_files):
        self.recent_files = []
        self.watched_extensions = watched_extensions
        self.max_files = max_files

    def on_modified(self, event):
        if not event.is_directory:
            if any(event.src_path.endswith(ext) for ext in self.watched_extensions):
                if event.src_path not in self.recent_files:
                    self.recent_files.insert(0, event.src_path)
                self.recent_files = self.recent_files[:self.max_files]

class Watcher:
    def __init__(self, config, path="."):
        self.path = path
        
        # Load from config
        self.watched_extensions = config.get("agent", "watched_extensions", ['.py', '.txt', '.md'])
        self.max_files = config.get("agent", "max_recent_files", 5)
        
        self.event_handler = FileChangeHandler(self.watched_extensions, self.max_files)
        self.observer = Observer()

    def start(self):
        self.observer.schedule(self.event_handler, self.path, recursive=True)
        self.observer.start()
        logger.info("[Watcher] Started monitoring...")

    def stop(self):
        self.observer.stop()
        self.observer.join()

    def get_recent_files(self) -> list:
        # If live events caught something, use them
        if self.event_handler.recent_files:
            return self.event_handler.recent_files

        # Fallback: scan disk timestamps (works on agent startup)
        folder = Path(self.path)
        all_files = []
        for file in folder.rglob('*'):
            if file.is_file() and file.suffix in self.watched_extensions:
                if '.git' in file.parts:
                    continue
                try:
                    all_files.append((str(file), file.stat().st_mtime))
                except Exception:
                    continue

        all_files.sort(key=lambda x: x[1], reverse=True)
        return [f[0] for f in all_files[:self.max_files]]