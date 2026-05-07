from github import Github
from app.config import GITHUB_TOKEN

client = Github(GITHUB_TOKEN)

def get_pull_request(repo_name, pr_number):
    repo = client.get_repo(repo_name)
    return repo.get_pull(pr_number)

def get_pr_diff(repo_name, pr_number):
    pr = get_pull_request(repo_name, pr_number)

    files = pr.get_files()

    diff_text = ""

    for file in files:
        diff_text += f"\nFILE: {file.filename}\n"
        diff_text += file.patch or ""

    return diff_text

def create_review_comment(repo_name, pr_number, body):
    pr = get_pull_request(repo_name, pr_number)
    pr.create_issue_comment(body)
