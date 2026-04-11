import time

class SnapshotBuilder:
    def __init__(self, watcher, git_context, idle_detector):
        self.watcher = watcher
        self.git_context = git_context
        self.idle_detector = idle_detector

    def build_snapshot(self) -> dict:
        # Recent files
        files = self.watcher.get_recent_files()

        # Git context
        git_data = self.git_context.get_context()

        # How long user was away
        idle_minutes = self.idle_detector.get_idle_minutes()

        snapshot = {
            "files": files if files else ["No recent files"],
            "branch": git_data.get("branch", "unknown"),
            "last_commit": git_data.get("last_commit", "unknown"),
            "diff_summary": git_data.get("diff_summary", "unknown"),
            "idle_minutes": idle_minutes,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        return snapshot