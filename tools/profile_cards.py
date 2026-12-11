"""Refresh the profile's generated parts: assets/stats.svg and the Recent work list.

Usage:
    GITHUB_TOKEN=... python tools/profile_cards.py [--user odinn-alt] [--dry-run]

Run daily by .github/workflows/profile-cards.yml and committed to this repo, so a
visitor's browser fetches nothing from a third-party stats service.

Reads public data only:
  - the contribution count GitHub already shows on the profile (private work is
    counted there without names, because the profile setting allows it),
  - public, non-fork repos: their stars and languages,
  - docs/worklog/YYYY-MM.md in public repos, for the newest worklog entries.

Before writing, the Recent work text is checked for emails, IPv4 addresses and
home-folder paths. If any is found, nothing is written and the run fails.
Standard library only.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request

API = "https://api.github.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- recent-work:start -->", "<!-- recent-work:end -->"
ENTRY = re.compile(r"^## (\d{4}-\d{2}-\d{2})(?: to [\d-]+)?:?\s*(.*)$", re.M)
LEAKS = [
    re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com)[\w-]+\.[\w.-]+"),
    re.compile(r"(?<![\d.])(?!0\.0\.0\.0)(?:\d{1,3}\.){3}\d{1,3}(?![\d.])"),
    re.compile(r"(?i)[a-z]:[\\/]+users[\\/]+\w+|/home/\w+"),
]
# Colours match assets/banner.svg.
BG, BG2, GRID, AMBER, TEXT, MUTED, DIM = ("#0f1722", "#1b2a3a", "#ffffff", "#e8a33d",
                                           "#f4f6f8", "#aebccb", "#7f93a8")
LANG_COLOURS = ["#e8a33d", "#5aa9e6", "#7bc47f", "#c678dd", "#e06c75", "#7f93a8"]


def call(path: str, body: dict | None = None):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Accept": "application/vnd.github+json",
                                          "User-Agent": "profile-cards"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def contributions(user: str) -> tuple[int, int]:
    q = ('query($u:String!){user(login:$u){contributionsCollection{'
         'contributionCalendar{totalContributions} totalPullRequestContributions}}}')
    c = call("/graphql", {"query": q, "variables": {"u": user}})["data"]["user"]["contributionsCollection"]
    return c["contributionCalendar"]["totalContributions"], c["totalPullRequestContributions"]


def public_repos(user: str) -> list[dict]:
    repos = call(f"/users/{user}/repos?type=owner&per_page=100")
    return [r for r in repos if not r["fork"] and not r["private"] and r["name"] != user]


def languages(user: str, repos: list[dict]) -> list[tuple[str, int]]:
    total: dict[str, int] = {}
    for r in repos:
        for lang, n in call(f"/repos/{user}/{r['name']}/languages").items():
            total[lang] = total.get(lang, 0) + n
    return sorted(total.items(), key=lambda kv: -kv[1])


def recent_work(user: str, repos: list[dict]) -> list[tuple[str, str, str, str]]:
    out = []
    for r in repos:
        try:
            files = call(f"/repos/{user}/{r['name']}/contents/docs/worklog")
        except Exception:
            continue
        months = sorted(f["name"] for f in files if re.fullmatch(r"\d{4}-\d{2}\.md", f["name"]))
        for name in months:
            blob = call(f"/repos/{user}/{r['name']}/contents/docs/worklog/{name}")
            text = base64.b64decode(blob["content"]).decode("utf-8-sig")
            url = f"https://github.com/{user}/{r['name']}/blob/HEAD/docs/worklog/{name}"
            for m in ENTRY.finditer(text):
                out.append((m.group(1), r["name"], m.group(2).strip() or "work log", url))
    out.sort(key=lambda e: (e[0], e[1]), reverse=True)
    return out


def stats_svg(user: str, contribs: int, prs: int, repos: list[dict], langs: list[tuple[str, int]],
              logged: int) -> str:
    rows = [("Contributions, last 12 months", f"{contribs:,}"),
            ("Pull requests opened", f"{prs:,}"),
            ("Public repos", str(len(repos))),
            ("Worklog entries in public repos", f"{logged:,}")]
    w, h = 820, 236
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
             f'role="img" aria-label="GitHub stats for {html.escape(user)}">',
             f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/>'
             f'<stop offset="1" stop-color="{BG2}"/></linearGradient></defs>',
             f'<rect width="{w}" height="{h}" rx="12" fill="url(#bg)"/>',
             f'<rect x="28" y="28" width="5" height="26" rx="2" fill="{AMBER}"/>',
             f'<text x="44" y="48" fill="{TEXT}" font-family="Segoe UI,Helvetica,Arial,sans-serif" '
             f'font-size="19" font-weight="700">GitHub at a glance</text>']
    for i, (label, value) in enumerate(rows):
        y = 92 + i * 30
        parts.append(f'<text x="44" y="{y}" fill="{MUTED}" font-family="Segoe UI,Helvetica,Arial,sans-serif" '
                     f'font-size="15">{html.escape(label)}</text>')
        parts.append(f'<text x="370" y="{y}" fill="{TEXT}" text-anchor="end" font-family="Consolas,monospace" '
                     f'font-size="16" font-weight="700">{html.escape(value)}</text>')
    # Language bar, public repos only.
    total = sum(n for _, n in langs) or 1
    langs = [(lang, n) for lang, n in langs if n / total >= 0.01]
    top = langs[:5]
    other = total - sum(n for _, n in top)
    if other / total >= 0.01:
        top.append(("Other", other))
    parts.append(f'<text x="420" y="48" fill="{TEXT}" font-family="Segoe UI,Helvetica,Arial,sans-serif" '
                 f'font-size="15" font-weight="700">Languages in public repos</text>')
    x = 420.0
    for i, (lang, n) in enumerate(top):
        width = 360 * n / total
        parts.append(f'<rect x="{x:.1f}" y="64" width="{max(width, 1):.1f}" height="10" '
                     f'fill="{LANG_COLOURS[i % len(LANG_COLOURS)]}"/>')
        x += width
    for i, (lang, n) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 420 + col * 180, 104 + row * 28
        parts.append(f'<circle cx="{lx + 6}" cy="{ly - 5}" r="5" fill="{LANG_COLOURS[i % len(LANG_COLOURS)]}"/>')
        parts.append(f'<text x="{lx + 18}" y="{ly}" fill="{MUTED}" font-family="Segoe UI,Helvetica,Arial,sans-serif" '
                     f'font-size="14">{html.escape(lang)} {100 * n / total:.0f}%</text>')
    parts.append(f'<text x="44" y="{h - 18}" fill="{DIM}" font-family="Consolas,monospace" font-size="12">'
                 f'Updated {dt.date.today().isoformat()} by a GitHub Action in this repo. '
                 f"Private work is counted without names.</text>")
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default="odinn-alt")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    repos = public_repos(a.user)
    contribs, prs = contributions(a.user)
    entries = recent_work(a.user, repos)
    svg = stats_svg(a.user, contribs, prs, repos, languages(a.user, repos), len(entries))
    # One line per (date, title): the same change made in several repos is listed once.
    grouped: dict[tuple[str, str], list[str]] = {}
    for d, repo, title, url in entries:
        grouped.setdefault((d, title), []).append(f"[{repo}]({url})")
    lines = [f"- **{d}** · {html.escape(title[:1].upper() + title[1:])} · {', '.join(links)}"
             for (d, title), links in grouped.items()][:8]
    block = "\n".join(lines) if lines else "- Nothing logged yet."
    if any(rx.search(block) for rx in LEAKS):
        print("LEAK in recent work text; nothing written", file=sys.stderr)
        return 1

    print(svg if a.dry_run else f"stats: {contribs} contributions, {prs} PRs, {len(repos)} repos")
    print(block)
    if a.dry_run:
        return 0
    with open(os.path.join(ROOT, "assets", "stats.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    path = os.path.join(ROOT, "README.md")
    readme = open(path, encoding="utf-8").read()
    i, j = readme.index(START) + len(START), readme.index(END)
    new = readme[:i] + "\n" + block + "\n" + readme[j:]
    if new != readme:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
