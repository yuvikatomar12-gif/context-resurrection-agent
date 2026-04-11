from git import Repo, InvalidGitRepositoryError

class GitContext:
    def __init__(self, repo_path="."):
        self.repo_path = repo_path

    def get_context(self) -> dict:
        try:
            repo = Repo(self.repo_path)

            # Current branch
            branch = repo.active_branch.name

            # Last commit message
            last_commit = repo.head.commit.message.strip()

            # Uncommitted changes (already tracked files)
            changed_files = [item.a_path for item in repo.index.diff(None)]

            # Untracked files (new files not yet added)
            untracked = repo.untracked_files

            # Build summary
            all_changes = changed_files + list(untracked)

            if all_changes:
                diff_summary = (
                    f"{len(all_changes)} file(s) modified/new: "
                    + ", ".join(all_changes[:3])
                )
            else:
                diff_summary = "No uncommitted changes"

            return {
                "branch": branch,
                "last_commit": last_commit,
                "diff_summary": diff_summary
            }

        except InvalidGitRepositoryError:
            return {
                "branch": "N/A",
                "last_commit": "Not a git repository",
                "diff_summary": "N/A"
            }

        except Exception as e:
            return {
                "branch": "unknown",
                "last_commit": "Could not read git history",
                "diff_summary": f"Git error: {str(e)}"
            }