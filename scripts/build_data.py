"""Regenerate data.json for the portfolio from the GitHub API (public data only).

Usage: GITHUB_TOKEN=... python scripts/build_data.py [user]
The token is optional locally but avoids the 60 requests/hour anonymous limit.
"""

import json
import os
import sys
import urllib.request
from pathlib import Path

USER = sys.argv[1] if len(sys.argv) > 1 else "axxess-triaxis"
ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "portfolio.config.json").read_text(encoding="utf-8"))


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "portfolio-builder"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    user = get(f"https://api.github.com/users/{USER}")
    repos = []
    page = 1
    while True:
        batch = get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner&sort=pushed")
        repos += batch
        if len(batch) < 100:
            break
        page += 1

    hidden = set(CONFIG.get("hidden", []))
    out = []
    for r in repos:
        if r["private"] or r["name"] in hidden or r["name"] == f"{USER}.github.io":
            continue
        out.append({
            "name": r["name"],
            "description": r["description"] or "",
            "url": r["html_url"],
            "homepage": r["homepage"] or "",
            "language": r["language"] or "",
            "stars": r["stargazers_count"],
            "forks": r["forks_count"],
            "fork": r["fork"],
            "topics": r.get("topics", []),
            "pushed_at": r["pushed_at"],
            "created_at": r["created_at"],
        })

    data = {
        "profile": {
            "login": user["login"],
            "name": user["name"] or user["login"],
            "avatar": user["avatar_url"],
            "url": user["html_url"],
            "blog": user["blog"] or "",
            "location": user["location"] or "",
            "followers": user["followers"],
            "public_repos": user["public_repos"],
        },
        "repos": out,
    }
    (ROOT / "data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote data.json: {len(out)} repos")


if __name__ == "__main__":
    main()
