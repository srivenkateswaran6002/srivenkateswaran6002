"""Draws your GitHub contribution calendar as an animated isometric SVG (light and dark)."""
import datetime as dt, json, os, sys, urllib.request

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"""

THEMES = {
    "light": dict(fg="#1f2328", mu="#59636e", tiles=["#ebedf0", "#b6d4fe", "#6ea8fe", "#2f81f7", "#0a53be"]),
    "dark": dict(fg="#f0f6fc", mu="#9198a1", tiles=["#1c222b", "#0c2d6b", "#1158c7", "#388bfd", "#79c0ff"]),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        sys.exit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def shade(colour, factor):
    return "#" + "".join(f"{int(int(colour[i:i + 2], 16) * factor):02x}" for i in (1, 3, 5))


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def render(cal, theme):
    c = THEMES[theme]
    days = [(w, d) for w, week in enumerate(cal["weeks"]) for d in week["contributionDays"]]
    peak = max((d["contributionCount"] for _, d in days), default=0)
    longest = run = 0
    for _, d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    tw, th, ox, oy = 13.5, 6.75, 100, 100
    out = ["<style>.c{animation:rise .6s ease-out both}"
           "@keyframes rise{from{opacity:0;transform:translateY(-18px)}}"
           "@media (prefers-reduced-motion:reduce){.c{animation:none}}</style>"]
    for w, d in sorted(days, key=lambda p: p[0] + p[1]["weekday"]):
        n, wd = d["contributionCount"], d["weekday"]
        level = 0 if not n else min(4, 1 + int(3.999 * (n / peak) ** 0.5))
        h = 3 + (80 * (n / peak) ** 0.6 if n else 0)
        x, y = ox + (w - wd) * tw, oy + (w + wd) * th
        a, b = tw * 0.9, th * 0.9
        top = c["tiles"][level]
        out.append(
            f'<g class="c" style="animation-delay:{w * 0.025:.2f}s">'
            f'<path d="M{x - a:.1f},{y - h:.1f}l{a:.1f},{b:.1f}v{h:.1f}l{-a:.1f},{-b:.1f}z" fill="{shade(top, .72)}"/>'
            f'<path d="M{x:.1f},{y + b - h:.1f}l{a:.1f},{-b:.1f}v{h:.1f}l{-a:.1f},{b:.1f}z" fill="{shade(top, .55)}"/>'
            f'<path d="M{x:.1f},{y - b - h:.1f}l{a:.1f},{b:.1f}l{-a:.1f},{b:.1f}l{-a:.1f},{-b:.1f}z" fill="{top}"/></g>')
    if cal["totalContributions"] is None:
        out.append(text(830, 40, "Waiting for the first workflow run", 16, c["mu"], anchor="end"))
    else:
        out.append(text(830, 52, f'{cal["totalContributions"]:,}', 40, c["fg"], 700, "end"))
        out.append(text(830, 76, "contributions in the last year", 14, c["mu"], anchor="end"))
        out.append(text(830, 120, f"{longest} days", 22, c["fg"], 600, "end"))
        out.append(text(830, 140, "longest streak", 14, c["mu"], anchor="end"))
        out.append(text(10, 440, f"{peak}", 22, c["fg"], 600))
        out.append(text(10, 460, "most in one day", 14, c["mu"]))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 520" width="840" height="520" '
            'role="img" aria-label="3D chart of GitHub contributions over the last year">' + "".join(out) + "</svg>")


def placeholder():
    today = dt.date.today()
    start = today - dt.timedelta(days=364 + (today.weekday() + 1) % 7)
    weeks = []
    for i in range((today - start).days + 1):
        if i % 7 == 0:
            weeks.append({"contributionDays": []})
        weeks[-1]["contributionDays"].append(
            {"date": str(start + dt.timedelta(i)), "contributionCount": 0, "weekday": i % 7})
    return {"totalContributions": None, "weeks": weeks}


if __name__ == "__main__":
    if "--placeholder" in sys.argv:
        calendar = placeholder()
    else:
        calendar = fetch(os.environ["GH_LOGIN"], os.environ["GH_TOKEN"])
    os.makedirs("assets", exist_ok=True)
    for name in THEMES:
        with open(f"assets/contrib-{name}.svg", "w") as f:
            f.write(render(calendar, name))
