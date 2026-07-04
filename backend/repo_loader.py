from pathlib import Path
from git import Repo


class GitHubLoader:
    def __init__(self, repos_dir: str = "repos"):
        self.repos_dir = Path(repos_dir)
        self.repos_dir.mkdir(exist_ok=True)

    def clone_repository(self, repo_url: str) -> str:
        """
        Clone a GitHub repository into the local repos directory.

        Args:
            repo_url: GitHub repository URL

        Returns:
            Path to the cloned repository
        """

        repo_name = repo_url.rstrip("/").split("/")[-1].replace(".git", "")
        destination = self.repos_dir / repo_name

        if destination.exists():
            print(f"Repository '{repo_name}' already exists.")
            return str(destination)

        Repo.clone_from(repo_url, destination)

        print(f"Repository cloned successfully to {destination}")

        return str(destination)