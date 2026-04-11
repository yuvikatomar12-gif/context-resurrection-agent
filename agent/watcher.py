import os
import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

WATCHED_EXTENSIONS = ['.py', '.txt', '.md', '.js', '.html', '.css', '.json']

class FileChangeHandler(FileSystemEventHandler):
    def __init__(self):
        self.recent_files = []

    def on_modified(self, event):
        if not event.is_directory:
            if any(event.src_path.endswith(ext) for ext in WATCHED_EXTENSIONS):
                if event.src_path not in self.recent_files:
                    self.recent_files.insert(0, event.src_path)
                self.recent_files = self.recent_files[:5]

class Watcher:
    def __init__(self, path="."):
        self.path = path
        self.event_handler = FileChangeHandler()
        self.observer = Observer()

    def start(self):
        self.observer.schedule(self.event_handler, self.path, recursive=True)
        self.observer.start()
        print("[Watcher] Started monitoring...")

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
            if file.is_file() and file.suffix in WATCHED_EXTENSIONS:
                if '.git' in file.parts:
                    continue
                try:
                    all_files.append((str(file), file.stat().st_mtime))
                except Exception:
                    continue

        all_files.sort(key=lambda x: x[1], reverse=True)
        return [f[0] for f in all_files[:5]]