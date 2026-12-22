#!/usr/bin/env python3
"""Build a repository-wide, SHA-deduplicated GitHub commit heatmap."""
from __future__ import annotations

import calendar
import json
import os
import sys
import time
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

API = "https://api.github.com"
USERNAME = os.environ.get("GITHUB_USERNAME", "").strip()
TOKEN = os.environ.get("GH_TOKEN", "").strip()
OUTPUT = Path("assets/commit-activity.svg")
PER_PAGE = 100
SEARCH_LIMIT = 1000
REQUEST_INTERVAL = 2.1
_last_request = 0.0


def github_get(url: str, allow_missing: bool = False) -> dict:
    global _last_request
    interval = REQUEST_INTERVAL if "/search/commits?" in url else 0.15
    delay = interval - (time.monotonic() - _last_request)
    if delay > 0:
        time.sleep(delay)

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-commit-activity",
        "Authorization": f"Bearer {TOKEN}",
    }

    for attempt in range(4):
        request = Request(url, headers=headers)
        try:
            with urlopen(request, timeout=40) as response:
                _last_request = time.monotonic()
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as error:
            _last_request = time.monotonic()
            body = error.read().decode("utf-8", errors="replace")
            if allow_missing and error.code in (404, 409):
                return []
            if error.code in (403, 429) and attempt < 3:
                retry_after = error.headers.get("Retry-After")
                reset_at = error.headers.get("X-RateLimit-Reset")
                if retry_after:
                    wait = int(retry_after)
                elif reset_at:
                    wait = max(5, int(reset_at) - int(time.time()) + 2)
                else:
                    wait = 10 * (attempt + 1)
                print(f"GitHub rate limit; retrying in {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            raise RuntimeError(f"GitHub API returned HTTP {error.code}: {body[:500]}") from error
        except URLError as error:
            if attempt == 3:
                raise RuntimeError(f"GitHub API request failed: {error}") from error
            time.sleep(3 * (attempt + 1))
    raise RuntimeError("GitHub API request failed after retries")


def search_range(start: date, end: date, commits: dict[str, tuple[date, str]]) -> None:
    """Fetch a date range; subdivide it before the 1,000-result API ceiling."""
    query = f"author:{USERNAME} author-date:{start.isoformat()}..{end.isoformat()}"
    params = {
        "q": query,
        "sort": "author-date",
        "order": "asc",
        "per_page": PER_PAGE,
        "page": 1,
    }
    result = github_get(API + "/search/commits?" + urlencode(params))
    total = int(result.get("total_count", 0))

    if total >= SEARCH_LIMIT and start < end:
        midpoint = start + timedelta(days=(end - start).days // 2)
        search_range(start, midpoint, commits)
        search_range(midpoint + timedelta(days=1), end, commits)
        return

    pages = min((total + PER_PAGE - 1) // PER_PAGE, SEARCH_LIMIT // PER_PAGE)
    payloads = [result]
    for page in range(2, pages + 1):
        page_params = dict(params)
        page_params["page"] = page
        payloads.append(github_get(API + "/search/commits?" + urlencode(page_params)))

    if result.get("incomplete_results"):
        print(f"GitHub marked {start}..{end} as incomplete; returned results are retained.", file=sys.stderr)

    for payload in payloads:
        for item in payload.get("items", []):
            sha = item.get("sha")
            commit = item.get("commit", {})
            raw_date = (commit.get("author") or {}).get("date") or (commit.get("committer") or {}).get("date")
            if not sha or not raw_date:
                continue
            try:
                commit_date = datetime.fromisoformat(raw_date.replace("Z", "+00:00")).date()
            except ValueError:
                continue
            repository = (item.get("repository") or {}).get("full_name", "unknown")
            commits.setdefault(sha, (commit_date, repository))


def month_ranges(start: date, end: date):
    cursor = date(start.year, start.month, 1)
    while cursor <= end:
        month_end = date(cursor.year, cursor.month, calendar.monthrange(cursor.year, cursor.month)[1])
        yield max(cursor, start), min(month_end, end)
        if cursor.month == 12:
            cursor = date(cursor.year + 1, 1, 1)
        else:
            cursor = date(cursor.year, cursor.month + 1, 1)


def level(count: int) -> str:
    if count <= 0:
        return "#161b22"
    if count == 1:
        return "#0e4429"
    if count <= 3:
        return "#006d32"
    if count <= 6:
        return "#26a641"
    return "#39d353"


def build_svg(counts: Counter, total: int, repository_count: int, today: date, start: date) -> str:
    grid_start = start - timedelta(days=(start.weekday() + 1) % 7)
    grid_end = today + timedelta(days=(5 - today.weekday()) % 7)
    days = (grid_end - grid_start).days + 1
    weeks = (days + 6) // 7
    cell, gap = 11, 3
    left, top = 44, 64
    step = cell + gap
    width = left + weeks * step + 22
    height = top + 7 * step + 42

    root = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg",
        "width": str(width),
        "height": str(height),
        "viewBox": f"0 0 {width} {height}",
        "role": "img",
        "aria-labelledby": "title desc",
    })
    ET.SubElement(root, "title", {"id": "title"}).text = "GitHub commit activity across repositories"
    ET.SubElement(root, "desc", {"id": "desc"}).text = (
        f"{total} distinct commits across {repository_count} repositories "
        f"from {start.isoformat()} to {today.isoformat()}."
    )

    def add_text(x, y, value, size=11, fill="#8b949e", weight="400"):
        node = ET.SubElement(root, "text", {
            "x": str(x), "y": str(y), "font-size": str(size),
            "fill": fill, "font-family": "Segoe UI, Arial, sans-serif",
            "font-weight": weight,
        })
        node.text = value

    add_text(0, 18, "COMMIT ACTIVITY", 10, "#8b949e", "700")
    add_text(0, 43, f"{total:,} commits", 19, "#e6edf3", "700")
    add_text(120, 42, f"across {repository_count} repositories  ·  last 365 days", 11)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for offset in range(days):
        current = grid_start + timedelta(days=offset)
        if current.day == 1 and current >= start:
            add_text(left + (offset // 7) * step, 58, month_names[current.month - 1], 10)

    for row, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        add_text(0, top + row * step + 9, label, 9)

    for offset in range(days):
        current = grid_start + timedelta(days=offset)
        column = offset // 7
        row = (current.weekday() + 1) % 7
        count = counts.get(current, 0) if start <= current <= today else 0
        rect = ET.SubElement(root, "rect", {
            "x": str(left + column * step),
            "y": str(top + row * step),
            "width": str(cell),
            "height": str(cell),
            "rx": "2",
            "fill": level(count),
        })
        ET.SubElement(rect, "title").text = f"{current.isoformat()}: {count} commit{'s' if count != 1 else ''}"

    legend_y = height - 13
    add_text(left, legend_y + 3, "Less", 9)
    for index, fill in enumerate(["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]):
        ET.SubElement(root, "rect", {
            "x": str(left + 34 + index * 16), "y": str(legend_y - 7),
            "width": "11", "height": "11", "rx": "2", "fill": fill,
        })
    add_text(left + 125, legend_y + 3, "More", 9)
    return ET.tostring(root, encoding="unicode")



def collect_owned_repository_branches(start: date, end: date, commits: dict[str, tuple[date, str]]) -> None:
    """Also include every branch in repositories owned by this account.

    Commit search is limited to default branches. The per-repository commits
    endpoint adds reachable commits from non-default branches in owned repos.
    """
    since = f"{start.isoformat()}T00:00:00Z"
    until = f"{end.isoformat()}T23:59:59Z"
    repo_page = 1

    while True:
        repositories = github_get(
            API + f"/users/{USERNAME}/repos?" + urlencode({
                "type": "owner", "sort": "pushed", "per_page": 100, "page": repo_page
            }),
            allow_missing=True,
        )
        if not repositories:
            break

        for repository in repositories:
            full_name = repository.get("full_name")
            if not full_name:
                continue

            branch_page = 1
            while True:
                branches = github_get(
                    API + f"/repos/{full_name}/branches?" + urlencode({
                        "per_page": 100, "page": branch_page
                    }),
                    allow_missing=True,
                )
                if not branches:
                    break

                for branch in branches:
                    branch_name = branch.get("name")
                    if not branch_name:
                        continue

                    commit_page = 1
                    while True:
                        payload = github_get(
                            API + f"/repos/{full_name}/commits?" + urlencode({
                                "sha": branch_name,
                                "author": USERNAME,
                                "since": since,
                                "until": until,
                                "per_page": 100,
                                "page": commit_page,
                            }),
                            allow_missing=True,
                        )
                        if not payload:
                            break

                        for item in payload:
                            sha = item.get("sha")
                            commit = item.get("commit", {})
                            raw_date = (
                                (commit.get("author") or {}).get("date")
                                or (commit.get("committer") or {}).get("date")
                            )
                            if not sha or not raw_date:
                                continue
                            try:
                                commit_date = datetime.fromisoformat(raw_date.replace("Z", "+00:00")).date()
                            except ValueError:
                                continue
                            commits.setdefault(sha, (commit_date, full_name))

                        if len(payload) < 100:
                            break
                        commit_page += 1

                if len(branches) < 100:
                    break
                branch_page += 1

        if len(repositories) < 100:
            break
        repo_page += 1


def main() -> None:
    if not USERNAME:
        raise RuntimeError("GITHUB_USERNAME is required")
    if not TOKEN:
        raise RuntimeError("GH_TOKEN is required")

    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=364)
    commits: dict[str, tuple[date, str]] = {}

    for range_start, range_end in month_ranges(start, today):
        search_range(range_start, range_end, commits)

    collect_owned_repository_branches(start, today, commits)
    counts = Counter(commit_date for commit_date, _ in commits.values())
    repositories = {repository for _, repository in commits.values()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_svg(counts, len(commits), len(repositories), today, start), encoding="utf-8")
    print(f"Wrote {OUTPUT}: {len(commits)} distinct commits across {len(repositories)} repositories")


if __name__ == "__main__":
    main()
