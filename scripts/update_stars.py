#!/usr/bin/env python3
"""Refresh the star counts in the profile README from the GitHub REST API.

Per-repo counts sit between markers such as
    <!-- stars:bbartling/open-fdd -->188<!-- /stars -->
and the totals line uses
    <!-- repos:count -->36<!-- /repos --> and <!-- stars:total -->347<!-- /stars -->
The totals count the owner's original (non-fork) public repositories and the
stars across them. Uses only the Python standard library.
"""

import json
import os
import re
import sys
import urllib.request

OWNER = os.environ.get("PROFILE_OWNER", "bbartling")
README = os.environ.get("README_PATH", "README.md")
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN")

STAR_RE = re.compile(r"(<!-- stars:([\w.-]+/[\w.-]+) -->)\d+(<!-- /stars -->)")
REPOS_RE = re.compile(r"(<!-- repos:count -->)\d+(<!-- /repos -->)")
TOTAL_RE = re.compile(r"(<!-- stars:total -->)\d+(<!-- /stars -->)")


def get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{OWNER}-profile-star-refresh",
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp), resp.headers


def repo_stars(full_name):
    data, _ = get(f"{API}/repos/{full_name}")
    return int(data["stargazers_count"])


def owner_totals():
    repos, page = [], 1
    while True:
        data, headers = get(f"{API}/users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        repos.extend(data)
        if 'rel="next"' not in (headers.get("Link") or ""):
            break
        page += 1
    original = [r for r in repos if not r["fork"] and not r["private"]]
    return len(original), sum(int(r["stargazers_count"]) for r in original)


def main():
    with open(README, encoding="utf-8", newline="") as fh:
        text = fh.read()

    names = sorted({m.group(2) for m in STAR_RE.finditer(text)})
    if not names or not REPOS_RE.search(text) or not TOTAL_RE.search(text):
        sys.exit("README is missing star-count markers; nothing updated.")

    stars = {name: repo_stars(name) for name in names}
    n_repos, n_stars = owner_totals()

    new = STAR_RE.sub(lambda m: f"{m.group(1)}{stars[m.group(2)]}{m.group(3)}", text)
    new = REPOS_RE.sub(lambda m: f"{m.group(1)}{n_repos}{m.group(2)}", new)
    new = TOTAL_RE.sub(lambda m: f"{m.group(1)}{n_stars}{m.group(2)}", new)

    for name in names:
        print(f"{name}: {stars[name]}")
    print(f"original public repos: {n_repos}; stars across them: {n_stars}")

    if new == text:
        print("Star counts already current; README unchanged.")
        return
    with open(README, "w", encoding="utf-8", newline="") as fh:
        fh.write(new)
    print("README updated.")


if __name__ == "__main__":
    main()
