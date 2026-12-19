"""Refresh and validate the public profile with Python's standard library."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

STATS = Path("assets/stats")
USER = "LXRDSZN"


def get(url, mime):
    with urlopen(Request(url, headers={"User-Agent": "LXRDSZN-profile/1.0"}), timeout=25) as response:
        if response.status != 200 or response.headers.get_content_type() != mime:
            raise ValueError(url)
        return response.read().decode()


def validate(name, svg):
    root = ET.fromstring(svg)
    if root.tag != "{http://www.w3.org/2000/svg}svg" or not len(root):
        raise ValueError(name)
    if re.search(r'(?i)<!DOCTYPE|<script|foreignObject|\bon\w+=|(?:href|src)="(?!#)|rate limit|something went wrong|bad credentials', svg):
        raise ValueError(name)
    if name == "snake" and "@keyframes" not in svg:
        raise ValueError("Missing animation")
    if name in ("most-commit-language", "productive-time"):
        label = "Top Languages by Commit" if name.startswith("most") else "UTC -6"
        if label not in svg or len(root.findall(".//{*}text")) < 2:
            raise ValueError(name)


def card(height, rows, shapes=""):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="{height}" viewBox="0 0 600 {height}">\n'
    svg += '<rect width="100%" height="100%" rx="12" fill="#1A1B26" stroke="#30363D" stroke-width="2"/>\n'
    for y, color, line in rows:
        svg += f'<text x="20" y="{y}" fill="#{color}" font-family="monospace" font-size="22">{escape(line)}</text>\n'
    return svg + shapes + '</svg>\n'


def overview(today, repos, stars, contributions, streak, langs):
    rows = [(35, "7AA2F7", f"GitHub  /  {today}")]
    shapes = '<path d="M20 154H580" stroke="#30363D"/>'
    for i, (value, title) in enumerate([(repos, "Repos"), (stars, "Stars"),
                                        (contributions, "Year total"), (streak, "Day streak")]):
        x = 75 + 146 * i
        shapes += f'<g text-anchor="middle" font-family="monospace"><text x="{x}" y="96" font-size="39" fill="#00F7F4">{value}</text><text x="{x}" y="129" font-size="19" fill="#C9D1D9">{title}</text></g>\n'
    rows.append((191, "7AA2F7", "Top languages by repository"))
    for i, (lang, count) in enumerate(langs.most_common(5)):
        y = 232 + i * 35
        rows.append((y, "C9D1D9", lang[:14]))
        color = ["00F7F4", "7AA2F7", "BB9AF7", "A9B1D6", "9ECE6A"][i]
        width = round(315 * count / max(langs.values()))
        shapes += f'<rect x="215" y="{y-14}" width="315" height="12" rx="6" fill="#212B3D"/><rect x="215" y="{y-14}" width="{width}" height="12" rx="6" fill="#{color}"/><text x="579" y="{y}" text-anchor="end" fill="#C9D1D9" font-size="22" font-family="monospace">{count}</text>\n'
    return card(rows[-1][0] + 26, rows, shapes)


def theme_summary(svg):
    for old, new in (("#1a1b27", "#1A1B26"), ("#70a5fd", "#7AA2F7"),
                     ("#38bdae", "#00F7F4"), ("#bf91f3", "#BB9AF7")):
        svg = svg.replace(old, new)
    return svg


def theme_snake(svg):
    colors = {"cs": "BB9AF7", "ce": "212B3D", "c0": "212B3D", "c1": "155468",
              "c2": "117F96", "c3": "0CCACD", "c4": "00F7F4"}
    for key, value in colors.items():
        svg = re.sub(rf"--{key}:[^;}}]+", f"--{key}:#{value}", svg)
    if "background-color:" not in svg:
        svg = svg.replace("<style>", "<style>svg{background-color:#1A1B26}", 1)
    return svg.replace("background-color:#0D1117", "background-color:#1A1B26")


def generate():
    repos = []
    for page in range(1, 101):
        batch = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}", "application/json"))
        repos.extend(batch)
        if len(batch) < 100:
            break
    if not repos or any(r["private"] for r in repos):
        raise ValueError("Unexpected repository list")
    langs = Counter(r["language"] for r in repos if r["language"])
    stars = sum(r["stargazers_count"] for r in repos)
    html = get(f"https://github.com/users/{USER}/contributions", "text/html")
    days = dict(re.findall(r'data-date="([\d-]+)" id="([^"]+)" data-level=', html))
    counts = dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>(No|[\d,]+) contributions? on ', html))
    today = datetime.now(ZoneInfo("America/Mexico_City")).date()
    values = []
    for offset in reversed(range(365)):
        key = (today - timedelta(days=offset)).isoformat()
        raw = counts[days[key]]
        values.append(0 if raw == "No" else int(raw.replace(",", "")))
    streak = 0
    for n in reversed(values):
        if not n:
            break
        streak += 1
    data = {"overview": overview(today, len(repos), stars, sum(values), streak, langs)}
    recent = values[-56:]
    bars = ""
    for i, value in enumerate(recent):
        h = round(98*value/max(1, max(recent)))
        color = "#00F7F4" if value else "#30363D"
        bars += f'<rect x="{20+i*10}" y="{150-h}" width="7" height="{h+2}" fill="{color}"/>\n'
    data["activity"] = card(177, [(34, "7AA2F7", f"Last 8 weeks  /  {sum(recent)} contributions")], bars)
    for name in ("most-commit-language", "productive-time"):
        data[name] = get(f"https://github-profile-summary-cards.vercel.app/api/cards/{name}?username={USER}&theme=tokyonight&utcOffset=-6", "image/svg+xml")
        data[name] = theme_summary(data[name])
    for name, svg in data.items():
        validate(name, svg)
    for name, svg in data.items():
        (STATS / f"{name}.svg").write_text(svg.strip()+"\n")


class ProfileHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.links = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "img":
            if not attr.get("alt"):
                raise ValueError("Missing image description")
            self.images.append(attr["src"])
        if tag == "a":
            if "href" in attr:
                self.links.append(attr["href"])
            if "name" in attr:
                self.anchors.add(attr["name"])


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        generate()
    if "--snake" in sys.argv:
        path = STATS / "snake.svg"
        svg = path.read_text()
        validate("snake", svg)
        path.write_text(theme_snake(svg))
    readme = Path("README.md").read_text()
    refs = ProfileHTML()
    refs.feed(readme)
    refs.close()
    images = refs.images + re.findall(r'!\[[^]]*\]\(([^)]+)\)', readme)
    if not images:
        raise ValueError("No profile images")
    for src in images:
        path = Path(src)
        if path.suffix != ".svg" or not path.resolve().is_relative_to(Path("assets").resolve()):
            raise ValueError(src)
        validate(path.stem, path.read_text())
    print(f"Validated {len(images)} SVG references")
    for url in refs.links + re.findall(r'(?<!!)\[[^]]+\]\(([^)]+)\)', readme):
        if url.startswith("#") and url[1:] not in refs.anchors:
            raise ValueError(url)
        if "--links" in sys.argv and url.startswith("https://"):
            get(url, "text/html")
            print("OK", url)
