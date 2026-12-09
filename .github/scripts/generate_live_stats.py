#!/usr/bin/env python3
"""Generate a bright, automatically refreshed GitHub profile stats SVG."""
import json
import os
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from html import escape

USERNAME = "powaromkar691-del"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def api(path):
    request = urllib.request.Request(
        "https://api.github.com" + path,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Authorization": f"Bearer {TOKEN}" if TOKEN else "",
            "User-Agent": "profile-live-stats",
        },
    )
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.load(response)

def fetch_repositories():
    repos = []
    for page in range(1, 11):
        batch = api(f"/users/{USERNAME}/repos?type=owner&per_page=100&sort=updated&page={page}")
        repos.extend(batch)
        if len(batch) < 100:
            break
    return repos

def main():
    user = api(f"/users/{USERNAME}")
    repos = fetch_repositories()
    stars = sum(repo.get("stargazers_count", 0) for repo in repos)
    forks = sum(repo.get("forks_count", 0) for repo in repos)

    languages = Counter()
    for repo in repos:
        if repo.get("fork"):
            continue
        try:
            languages.update(api(f"/repos/{USERNAME}/{repo['name']}/languages"))
        except Exception as error:
            print(f"Skipping language data for {repo['name']}: {error}")

    events = api(f"/users/{USERNAME}/events/public?per_page=100")
    cutoff = datetime.now(timezone.utc) - timedelta(days=7)
    commits_7d = 0
    for event in events:
        if event.get("type") != "PushEvent":
            continue
        created = datetime.fromisoformat(event["created_at"].replace("Z", "+00:00"))
        if created >= cutoff:
            commits_7d += len(event.get("payload", {}).get("commits", []))

    top_languages = languages.most_common(5)
    language_text = "  ·  ".join(f"{name} {round(value / sum(languages.values()) * 100)}%" for name, value in top_languages) if languages else "Language data unavailable"

    cards = [
        ("PUBLIC REPOSITORIES", str(user.get("public_repos", 0)), "↗"),
        ("TOTAL STARS", str(stars), "★"),
        ("FOLLOWERS", str(user.get("followers", 0)), "◎"),
        ("COMMITS · 7 DAYS", str(commits_7d), "⌁"),
    ]
    card_svg = []
    for index, (label, value, icon) in enumerate(cards):
        x = 24 + index * 244
        card_svg.append(f"""
        <g transform="translate({x},78)">
          <rect width="224" height="112" rx="15" fill="#101D31" stroke="#25415E"/>
          <text x="18" y="31" fill="#7DD3FC" font-size="11" font-weight="700" letter-spacing="1.2">{escape(label)}</text>
          <text x="18" y="82" fill="#FFFFFF" font-size="38" font-weight="800">{escape(value)}</text>
          <text x="194" y="78" text-anchor="end" fill="#22D3EE" font-size="22">{escape(icon)}</text>
        </g>""")

    updated = datetime.now(timezone.utc).strftime("%d %b %Y · %H:%M UTC")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="265" viewBox="0 0 1000 265" role="img" aria-label="Live GitHub profile statistics for {USERNAME}">
      <defs>
        <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#081426"/><stop offset="1" stop-color="#111B38"/></linearGradient>
        <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#60A5FA"/></linearGradient>
      </defs>
      <rect width="1000" height="265" rx="20" fill="url(#bg)" stroke="#294768"/>
      <rect x="24" y="22" width="5" height="30" rx="2" fill="url(#accent)"/>
      <text x="42" y="44" fill="#F8FAFC" font-size="20" font-weight="800">GITHUB ACTIVITY</text>
      <text x="976" y="42" text-anchor="end" fill="#67E8F9" font-size="11" font-weight="700">AUTO-REFRESH · EVERY 5 MIN</text>
      {''.join(card_svg)}
      <text x="26" y="222" fill="#7DD3FC" font-size="11" font-weight="700" letter-spacing="1">TOP LANGUAGES</text>
      <text x="157" y="222" fill="#F8FAFC" font-size="12">{escape(language_text)}</text>
      <text x="976" y="246" text-anchor="end" fill="#94A3B8" font-size="10">Updated {escape(updated)} · Public GitHub API</text>
    </svg>'''
    os.makedirs("assets", exist_ok=True)
    with open("assets/live-github-stats.svg", "w", encoding="utf-8") as output:
        output.write(svg)
    print(f"Generated stats: {len(repos)} repos, {stars} stars, {commits_7d} public event commits in 7 days")

if __name__ == "__main__":
    main()
