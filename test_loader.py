from backend.repo_loader import GitHubLoader

loader = GitHubLoader()

path = loader.clone_repository(
    "https://github.com/langchain-ai/langchain.git"
)

print(path)