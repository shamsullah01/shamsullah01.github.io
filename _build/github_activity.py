"""Refresh the GitHub contribution graph on the homepage.

Reads the public contribution calendar for USER from github.com (no token needed), draws it as an inline SVG
in the site's colours, and replaces everything between <!-- GITHUB:START --> and <!-- GITHUB:END --> in index.html.
Run from the repo root:   python _build/github_activity.py
A weekly GitHub Action (.github/workflows/github-activity.yml) runs it and commits any change.
"""
import os
import re
import sys
import urllib.request
from datetime import date
from html import escape

USER = "shamsullah01"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "index.html")
COLORS = ["rgba(255,255,255,.07)", "#0e4429", "#006d32", "#26a641", "#39d353"]  # level 0..4, GitHub green
CELL, GAP = 11, 3


def fetch():
    req = urllib.request.Request(
        f"https://github.com/users/{USER}/contributions",
        headers={"User-Agent": "Mozilla/5.0 (portfolio contribution graph)", "X-Requested-With": "XMLHttpRequest"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def parse(html):
    total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    tips = dict(re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>([^<]*)</tool-tip>', html))
    days = []
    for d, cid, level in re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-[\d-]+)" data-level="(\d)"', html):
        row, col = (int(x) for x in cid.rsplit("-", 2)[-2:])
        m = re.match(r"(\d+) contribution", tips.get(cid, ""))
        days.append({"date": d, "row": row, "col": col, "level": int(level), "count": int(m.group(1)) if m else 0})
    if not total or len(days) < 300:
        raise SystemExit("Could not read the contribution calendar; leaving index.html unchanged.")
    return total.group(1), days


def svg(days):
    cols = max(x["col"] for x in days) + 1
    top = 16
    w, h = cols * (CELL + GAP), top + 7 * (CELL + GAP)
    parts = []
    seen = set()
    for x in sorted(days, key=lambda x: (x["col"], x["row"])):  # month labels on the first week of each month
        d = date.fromisoformat(x["date"])
        if x["row"] == 0 and d.day <= 7 and (d.year, d.month) not in seen and x["col"] < cols - 1:
            seen.add((d.year, d.month))
            parts.append(f'<text x="{x["col"] * (CELL + GAP)}" y="10">{d.strftime("%b")}</text>')
    for x in days:
        d = date.fromisoformat(x["date"])
        label = f'{x["count"] or "No"} contribution{"" if x["count"] == 1 else "s"} on {d.strftime("%-d %b %Y")}'
        parts.append(f'<rect x="{x["col"] * (CELL + GAP)}" y="{top + x["row"] * (CELL + GAP)}" width="{CELL}" height="{CELL}" '
                     f'rx="2" fill="{COLORS[x["level"]]}"><title>{escape(label)}</title></rect>')
    return (f'<svg class="gh-cal" viewBox="0 0 {w} {h}" role="img" aria-label="GitHub contribution calendar for the last year" '
            f'preserveAspectRatio="xMinYMin meet">{"".join(parts)}</svg>')


def block(total, days):
    legend = "".join(f'<i style="background:{c}"></i>' for c in COLORS)
    return f"""<!-- GITHUB:START -->
  <div class="gh reveal">
    <div class="gh-head">
      <h3><span>{total}</span> contributions on GitHub in the last year</h3>
      <a href="https://github.com/{USER}" target="_blank" rel="noopener">github.com/{USER} ↗</a>
    </div>
    <div class="gh-scroll">{svg(days)}</div>
    <div class="gh-foot"><span>Updated {date.today().strftime("%-d %B %Y")}</span><span class="gh-legend">Less {legend} More</span></div>
  </div>
  <!-- GITHUB:END -->"""


def main():
    total, days = parse(fetch())
    html = open(INDEX, encoding="utf-8").read()
    new, n = re.subn(r"<!-- GITHUB:START -->.*?<!-- GITHUB:END -->", lambda m: block(total, days), html, flags=re.S)
    if n != 1:
        sys.exit("GITHUB markers not found in index.html")
    # Only rewrite when the graph itself changed (ignore the 'Updated' date), so weekly runs don't churn.
    strip = lambda s: re.sub(r"<span>Updated [^<]*</span>", "", s)
    if strip(new) != strip(html):
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
        print(f"updated: {total} contributions")
    else:
        print("no change")


if __name__ == "__main__":
    main()
