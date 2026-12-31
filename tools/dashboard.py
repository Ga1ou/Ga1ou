"""Draw assets/dashboard.svg and assets/dashboard-dark.svg and refresh the to-do list in README.md from the data below.

To update the profile page: edit PROJECTS (tick or add items), then run

    python tools/dashboard.py

and commit the two files it changes. The repository count and the languages are read from
GitHub when it can be reached; .github/workflows/dashboard.yml runs this every Monday.
"""
import io
import json
import math
import os
import re
import urllib.request
from datetime import date

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# ---- The data. True means done. --------------------------------------------------
PROJECTS = [
    ("get_train_ticket", "https://github.com/Ga1ou/get_train_ticket", [
        ("Fill in the Taiwan Railway search and booking forms automatically", True),
        ("Pick the station, weekday and time in a window", True),
        ("Enter the ID number in the window", True),
        ("Build and publish the exe automatically when a tag is pushed", True),
        ("Automated tests", True),
        ("User guide on the wiki", True),
        ("Book a real ticket with the new window to confirm it works", False),
        ("Add Chu-Kuang, Puyuma and other train types to the menu", True),
        ("Search the five new train types on the real Taiwan Railway site", False),
        ("Phone page that works from a link", True),
        ("Book a ticket on a real phone by following the cheat sheet", False),
    ]),
    ("hsr_ticket", "https://github.com/Ga1ou/hsr_ticket", [
        ("Pick the train and enter the passenger in a window", True),
        ("Booking cheat sheet with one-click copy", True),
        ("Build and publish the exe automatically when a tag is pushed", True),
        ("Automated tests", True),
        ("Go through a real booking with the cheat sheet", True),
        ("Phone page that works from a link", True),
        ("Book a ticket on a real phone by following the cheat sheet", False),
        ("Support return tickets and other ticket types", False),
        ("Choose between this and hsr_scheduler, and keep only one", False),
    ]),
    ("book_restaurant", "https://github.com/Ga1ou/book_restaurant", [
        ("Pick the restaurant, party size, date and time in a window", True),
        ("Booking cheat sheet with one-click copy and a back button", True),
        ("Build and publish the exe automatically when a tag is pushed", True),
        ("Automated tests", True),
        ("Phone page that works from a link", True),
        ("Try calling, LINE and adding to the home screen on a real phone", False),
        ("Open all 38 restaurant booking links to check them", False),
        ("Book a real table by following the cheat sheet", False),
    ]),
    ("booking_toolbox", "https://github.com/Ga1ou/-booking_toolbox", [
        ("iPhone app whose home screen lists the three tools", True),
        ("Build on a cloud Mac and test on an iPhone simulator automatically", True),
        ("Install it on a real iPhone with Xcode on a Mac", False),
        ("Try copying, calling and opening the booking pages on a real iPhone", False),
    ]),
    ("slaude_pic", "https://github.com/Ga1ou/slaude_pic", [
        ("14 illustrations in different styles", True),
        ("Showcase page", True),
        ("Pick the favourite styles", False),
    ]),
    ("Account and security", "https://github.com/Ga1ou", [
        ("Turn on two-factor authentication on GitHub", True),
        ("Turn on security scanning and branch protection for the public booking tools", True),
        ("Remove phone numbers from old history", True),
        ("Turn on security scanning for the other public repos", False),
    ]),
    ("selenium_sports", "https://github.com/Ga1ou/selenium_sports", [
        ("Open the badminton court booking page automatically at the set time", True),
        ("Scheduling script with a chosen weekday and time", True),
        ("Automated tests", True),
        ("Install the schedule on the home computer", False),
        ("Confirm what time court booking actually opens", False),
    ]),
]
# How the public repositories are built. These numbers are only used when GitHub cannot be reached.
OWNER = "Ga1ou"
LANGUAGES = ["Python", "Jupyter Notebook", "HTML"]   # each keeps its own colour; anything else is "其他"
BUILT_WITH = [("Python", 12), ("Jupyter Notebook", 5), ("HTML", 3), ("其他", 3)]
STATS = [("可下載的 exe", "4", "台鐵、高鐵 ×2、餐廳"), ("自動測試", "239", "台鐵、高鐵、羽球、餐廳、app")]


def built_with():
    """Count the public repositories by main language, from GitHub; the numbers above if that fails."""
    request = urllib.request.Request("https://api.github.com/users/%s/repos?per_page=100&type=owner" % OWNER,
                                     headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-dashboard"})
    if os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    try:
        with urllib.request.urlopen(request, timeout=20) as answer:
            repos = json.load(answer)
    except Exception as problem:   # offline, rate limit: keep the last known numbers
        print("GitHub could not be reached (%s); using the numbers in this file" % problem)
        return BUILT_WITH
    counts = dict.fromkeys(LANGUAGES + ["其他"], 0)
    for repo in repos:
        counts[repo["language"] if repo["language"] in LANGUAGES else "其他"] += 1
    return list(counts.items())

# ---- Colours: surface, tile, grid, three inks, the four series colours, "not done yet".
# Each set of series colours passes the palette validator on its own surface.
THEMES = {
    "dashboard.svg": ("#FCFCFB", "#F3F1EC", "#E9E6E0", "#1F2A30", "#5B6770", "#8A949B",
                      ["#3A78B0", "#D2693F", "#2E9E83", "#B8860B"], "#C9C5BD"),
    "dashboard-dark.svg": ("#161B22", "#1F2630", "#2D3540", "#E6EAEE", "#A9B3BD", "#7D8893",
                           ["#4A8AC4", "#D2693F", "#2E9E83", "#B8860B"], "#4A5562"),
}
SANS = "font-family=\"'Helvetica Neue', Helvetica, Arial, 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif\""
SERIF = "font-family=\"Georgia, 'Noto Serif TC', 'Songti TC', 'PMingLiU', serif\""


def text(x, y, content, size, fill, weight=400, anchor="start", family=SANS):
    return ('<text x="%s" y="%s" %s font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>'
            % (x, y, family, size, weight, fill, anchor, content))


def ring(cx, cy, radius, width, parts):
    """A ring chart. parts: (share, colour). A 2-unit gap of surface separates the segments."""
    around = 2 * math.pi * radius
    out, start = [], 0.0
    for share, colour in parts:
        length = max(share * around - 2, 0)
        out.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s" stroke-dasharray="%.2f %.2f" '
                   'stroke-dashoffset="%.2f" transform="rotate(-90 %s %s)"/>'
                   % (cx, cy, radius, colour, width, length, around - length, -start, cx, cy))
        start += share * around
    return "".join(out)


def draw(languages, colours):
    """The picture as SVG text, in one set of colours."""
    SURFACE, TILE, GRID, INK, INK2, INK3, SERIES, REST = colours
    whole = sum(count for _, count in languages)
    done = sum(1 for _, _, items in PROJECTS for _, ok in items if ok)
    total = sum(len(items) for _, _, items in PROJECTS)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="620" viewBox="0 0 1000 620" role="img" aria-labelledby="t d">',
             '<title id="t">專案儀表板</title>',
             '<desc id="d">Four figures, a bar chart of how complete each project is, a ring chart of what the repositories are built with, '
             'and a ring chart of finished and open to-do items. The same numbers are in the list below the picture.</desc>',
             '<rect x="0.5" y="0.5" width="999" height="619" rx="28" fill="%s" stroke="%s"/>' % (SURFACE, GRID),
             text(40, 58, "專案儀表板", 28, INK, 700, family=SERIF),
             text(960, 56, "更新 %s" % date.today().strftime("%Y-%m-%d"), 14, INK3, anchor="end")]

    # four figures
    tiles = [("公開專案", str(whole), "個 repo")] + STATS + [("待辦完成", "%d / %d" % (done, total), "完成 %d%%" % round(100 * done / total))]
    for i, (label, value, note) in enumerate(tiles):
        x = 40 + i * 235
        parts.append('<rect x="%d" y="82" width="215" height="96" rx="14" fill="%s"/>' % (x, TILE))
        parts.append(text(x + 18, 110, label, 14, INK2))
        parts.append(text(x + 18, 150, value, 32, INK, 700))
        parts.append(text(x + 197, 164, note, 12, INK3, anchor="end"))

    # bars: one hue, because every bar measures the same thing
    parts.append(text(40, 226, "各專案完成度", 17, INK, 700))
    parts.append(text(40, 246, "已完成的項目 ÷ 全部項目", 13, INK3))
    step = min(64, 280 // max(len(PROJECTS) - 1, 1))   # more projects sit closer, so the last bar stays inside the frame
    for i, (name, _, items) in enumerate(PROJECTS):
        y = 274 + i * step
        finished = sum(1 for _, ok in items if ok)
        share = finished / len(items)
        parts.append(text(40, y, name, 15, INK, 600))
        parts.append(text(480, y, "%d / %d 項" % (finished, len(items)), 13, INK3, anchor="end"))
        parts.append('<rect x="40" y="%d" width="440" height="14" rx="7" fill="%s"/>' % (y + 12, GRID))
        parts.append('<rect x="40" y="%d" width="%.1f" height="14" rx="7" fill="%s"/>' % (y + 12, 440 * share, SERIES[0]))
        parts.append(text(540, y + 25, "%d%%" % round(100 * share), 16, INK, 700, anchor="end"))

    # ring: what the repositories are built with
    parts.append('<line x1="580" y1="206" x2="580" y2="580" stroke="%s"/>' % GRID)
    parts.append(text(610, 226, "專案用什麼做的", 17, INK, 700))
    parts.append(text(610, 246, "%d 個公開 repo" % whole, 13, INK3))
    parts.append(ring(690, 330, 54, 24, [(count / whole, SERIES[i]) for i, (_, count) in enumerate(languages) if count]))
    parts.append(text(690, 327, str(whole), 26, INK, 700, anchor="middle"))
    parts.append(text(690, 346, "個", 12, INK3, anchor="middle"))
    for i, (name, count) in enumerate(languages):
        y = 290 + i * 28
        parts.append('<rect x="786" y="%d" width="12" height="12" rx="3" fill="%s"/>' % (y - 11, SERIES[i]))
        parts.append(text(806, y, name, 14, INK2))
        parts.append(text(960, y, "%d 個" % count, 14, INK, 600, anchor="end"))

    # ring: to-do items
    parts.append(text(610, 440, "待辦事項", 17, INK, 700))
    parts.append(text(610, 460, "全部 %d 項" % total, 13, INK3))
    parts.append(ring(690, 526, 44, 20, [(done / total, SERIES[2]), ((total - done) / total, GRID)]))
    parts.append(text(690, 532, "%d%%" % round(100 * done / total), 20, INK, 700, anchor="middle"))
    for i, (name, count, colour) in enumerate([("已完成", done, SERIES[2]), ("還沒做", total - done, REST)]):
        y = 516 + i * 28
        parts.append('<rect x="786" y="%d" width="12" height="12" rx="3" fill="%s"/>' % (y - 11, colour))
        parts.append(text(806, y, name, 14, INK2))
        parts.append(text(960, y, "%d 項" % count, 14, INK, 600, anchor="end"))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def build():
    languages = built_with()
    done = sum(1 for _, _, items in PROJECTS for _, ok in items if ok)
    total = sum(len(items) for _, _, items in PROJECTS)
    for name, colours in THEMES.items():
        with io.open(os.path.join(ROOT, "assets", name), "w", encoding="utf-8", newline="\n") as file:
            file.write(draw(languages, colours))

    # the same numbers as text, for the README
    lines = ["| Project | Done | Progress |", "| --- | :-: | :-: |"]
    for name, link, items in PROJECTS:
        finished = sum(1 for _, ok in items if ok)
        lines.append("| [%s](%s) | %d / %d | %d%% |" % (name, link, finished, len(items), round(100 * finished / len(items))))
    lines.append("")
    for name, link, items in PROJECTS:
        lines.append("**%s**" % name)
        lines.append("")
        lines += ["- [%s] %s" % ("x" if ok else " ", item) for item, ok in items]
        lines.append("")
    path = os.path.join(ROOT, "README.md")
    readme = io.open(path, encoding="utf-8", newline="").read()
    block = "<!-- todo:start -->\n" + "\n".join(lines).rstrip() + "\n<!-- todo:end -->"
    readme, count = re.subn(r"<!-- todo:start -->.*?<!-- todo:end -->", lambda m: block, readme, flags=re.S)
    if count != 1:
        raise SystemExit("README.md has no <!-- todo:start --> ... <!-- todo:end --> block")
    io.open(path, "w", encoding="utf-8", newline="").write(readme)
    print("both pictures and the README list are up to date: %d of %d done" % (done, total))


if __name__ == "__main__":
    build()
