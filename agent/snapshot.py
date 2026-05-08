import time

class SnapshotBuilder:
    def __init__(self, watcher, git_context, idle_detector, window_tracker):
        self.watcher = watcher
        self.git_context = git_context
        self.idle_detector = idle_detector
        self.window_tracker = window_tracker

    def build_snapshot(self, mode="work") -> dict:
        idle_minutes = self.idle_detector.get_idle_minutes()
        
        snapshot = {
            "mode": mode,
            "idle_minutes": idle_minutes,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        if mode == "work":
            # Collect Work Mode context (Code & Git)
            files = self.watcher.get_recent_files()
            git_data = self.git_context.get_context()
            
            snapshot["files"] = files if files else ["No recent files"]
            snapshot["branch"] = git_data.get("branch", "unknown")
            snapshot["last_commit"] = git_data.get("last_commit", "unknown")
            snapshot["diff_summary"] = git_data.get("diff_summary", "unknown")
            snapshot["diff_snippet"] = git_data.get("diff_snippet", "N/A")
            
        elif mode == "global":
            # Collect Global Mode context (Active Windows)
            windows = self.window_tracker.get_recent_windows()
            snapshot["recent_windows"] = windows if windows else ["Desktop / No active windows"]

        return snapshot