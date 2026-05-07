from fastapi import FastAPI, Request

from app.github_client import (
    get_pr_diff,
    create_review_comment,
)

from app.agents.reviewer_agent import run_full_review

app = FastAPI()

@app.post("/webhook")
async def github_webhook(request: Request):
    payload = await request.json()

    if payload.get("action") != "opened":
        return {"status": "ignored"}

    pr = payload["pull_request"]
    repo = payload["repository"]["full_name"]
    pr_number = pr["number"]

    diff = get_pr_diff(repo, pr_number)

    review_result = run_full_review(diff)

    create_review_comment(
        repo_name=repo,
        pr_number=pr_number,
        body=review_result,
    )

    return {"status": "success"}
