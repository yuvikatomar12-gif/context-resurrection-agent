from git import Repo, InvalidGitRepositoryError
import logging

logger = logging.getLogger(__name__)

class GitContext:
    def __init__(self, repo_path="."):
        self.repo_path = repo_path

    def get_context(self) -> dict:
        try:
            repo = Repo(self.repo_path)

            # Current branch
            try:
                branch = repo.active_branch.name
            except TypeError:
                branch = "detached"

            # Last commit message
            try:
                last_commit = repo.head.commit.message.strip()
            except ValueError:
                last_commit = "No commits yet"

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
                
            # Get an actual diff snippet (limit to first 500 characters to avoid huge prompts)
            diff_snippet = ""
            if changed_files:
                diff_text = repo.git.diff()
                if len(diff_text) > 500:
                    diff_snippet = diff_text[:500] + "\n...[truncated]"
                else:
                    diff_snippet = diff_text
            else:
                diff_snippet = "No tracked file modifications."

            return {
                "branch": branch,
                "last_commit": last_commit,
                "diff_summary": diff_summary,
                "diff_snippet": diff_snippet
            }

        except InvalidGitRepositoryError:
            return {
                "branch": "N/A",
                "last_commit": "Not a git repository",
                "diff_summary": "N/A",
                "diff_snippet": "N/A"
            }

        except Exception as e:
            logger.error(f"GitContext error: {e}")
            return {
                "branch": "unknown",
                "last_commit": "Could not read git history",
                "diff_summary": f"Git error: {str(e)}",
                "diff_snippet": "N/A"
            }