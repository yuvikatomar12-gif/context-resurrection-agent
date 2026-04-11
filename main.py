import time
from agent.watcher import Watcher
from agent.git_context import GitContext
from agent.idle import IdleDetector
from agent.snapshot import SnapshotBuilder
from agent.briefer import Briefer
from agent.notifier import show_briefing_modal

def main():
    print("=" * 50)
    print("  Context Resurrection Agent — Starting...")
    print("=" * 50)

    watcher = Watcher(path=".")
    git = GitContext(repo_path=".")
    idle = IdleDetector(idle_threshold=30)
    snapshot_builder = SnapshotBuilder(watcher, git, idle)
    briefer = Briefer()

    watcher.start()

    print("[Agent] Monitoring your work. Press Ctrl+C to stop.\n")

    idle_message_shown = False

    try:
        while True:
            time.sleep(1)

            state = idle.check_idle()

            if state == "idle":
                if not idle_message_shown:
                    print("[Agent] User went idle...")
                    idle_message_shown = True

            elif state == "return":
                idle_message_shown = False
                print("[Agent] Return detected — generating briefing...")
                snapshot = snapshot_builder.build_snapshot()
                briefing = briefer.generate_briefing(snapshot)

                # Show popup modal instead of terminal output
                show_briefing_modal(briefing, snapshot)

    except KeyboardInterrupt:
        print("\n[Agent] Shutting down. Goodbye!")
        watcher.stop()

if __name__ == "__main__":
    main()