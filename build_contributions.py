"""Build the contribution heatmap (GitHub + optional GitLab) in the Ktask glass style.

Environment:
  GITHUB_LOGIN   GitHub user (default huynhkhandev-cloud). Reads the public calendar page.
  GH_TOKEN       optional personal access token (read:user) of the SAME user: adds private contributions.
  GITLAB_URL     e.g. https://gitlab.com  (optional; leave empty to skip GitLab)
  GITLAB_USER    GitLab username
  GITLAB_TOKEN   optional read_api token. Without it the public calendar.json is used,
                 which works only if the profile and its activity are public.

Output: assets/contributions-light.svg and assets/contributions-dark.svg
"""
import datetime as dt, html, json, os, re, urllib.request, urllib.parse
from collections import defaultdict

import build_assets as ba

LOGIN = os.environ.get("GITHUB_LOGIN", "huynhkhandev-cloud")
GL_URL = os.environ.get("GITLAB_URL", "").rstrip("/")
GL_USER = os.environ.get("GITLAB_USER", "")
GL_TOKEN = os.environ.get("GITLAB_TOKEN", "")
UA = {"User-Agent": "Mozilla/5.0 (profile-readme-builder)"}


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


GH_TOKEN = os.environ.get("GH_TOKEN", "")
GQL = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){
contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""


def github_days_graphql(login):
    """Includes private contributions when the token belongs to the same user."""
    to = dt.datetime.now(dt.timezone.utc)
    body = json.dumps({"query": GQL, "variables": {"login": login, "to": to.isoformat(),
                       "from": (to - dt.timedelta(days=364)).isoformat()}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body,
                                 headers={**UA, "Authorization": f"bearer {GH_TOKEN}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read())
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def github_days(login):
    if GH_TOKEN:
        try:
            return github_days_graphql(login)
        except Exception as exc:
            print("GraphQL failed, using the public page:", exc)
    page = get(f"https://github.com/users/{login}/contributions")
    labels = {m.group(1): m.group(2) for m in re.finditer(r'for="(contribution-day-component-[\d-]+)"[^>]*>([^<]*)<', page)}
    days = {}
    for m in re.finditer(r'data-date="(\d{4}-\d{2}-\d{2})" id="(contribution-day-component-[\d-]+)"', page):
        label = labels.get(m.group(2), "")
        n = re.match(r"(\d+) contribution", label.strip())
        days[m.group(1)] = int(n.group(1)) if n else 0
    return days


def gitlab_days():
    if not (GL_URL and GL_USER):
        return {}
    if not GL_TOKEN:  # public calendar
        raw = get(f"{GL_URL}/users/{urllib.parse.quote(GL_USER)}/calendar.json")
        return {d: int(n) for d, n in json.loads(raw).items()}
    hdr = {"PRIVATE-TOKEN": GL_TOKEN}
    users = json.loads(get(f"{GL_URL}/api/v4/users?username={urllib.parse.quote(GL_USER)}", hdr))
    if not users:
        return {}
    after = (dt.date.today() - dt.timedelta(days=365)).isoformat()
    days, page = defaultdict(int), 1
    while True:
        batch = json.loads(get(f"{GL_URL}/api/v4/users/{users[0]['id']}/events?after={after}&per_page=100&page={page}", hdr))
        if not batch:
            break
        for e in batch:
            days[e["created_at"][:10]] += 1
        page += 1
    return dict(days)


def render(theme, gh, gl):
    t = ba.THEMES[theme]
    today = dt.date.today()
    start = today - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)  # back to Sunday
    total = {}
    d = start
    while d <= today:
        k = d.isoformat()
        total[k] = gh.get(k, 0) + gl.get(k, 0)
        d += dt.timedelta(days=1)
    big = sorted(v for v in total.values() if v)
    def level(n):
        if n == 0: return 0
        q = [big[int(len(big) * p)] for p in (.25, .5, .75)] if big else [1, 2, 3]
        return 1 + sum(n > x for x in q)
    alphas = [0, .28, .52, .76, 1]

    cell, gap, x0, y0 = 15, 4, 84, 116
    weeks = (today - start).days // 7 + 1
    width = ba.W
    body = [ba.glass(40, 20, 1120, 292, 28, t, True)]
    gh_sum, gl_sum = sum(gh.get(k, 0) for k in total), sum(gl.get(k, 0) for k in total)
    all_sum = gh_sum + gl_sum
    body.append(ba.text(72, 72, f"{all_sum:,} contributions in the last year", 26, t["text"], 800, extra='letter-spacing="-.5"'))
    src = f"GitHub {gh_sum:,}" + (f"  ·  GitLab {gl_sum:,}" if GL_URL and GL_USER else "")
    body.append(ba.text(1128, 70, src, 14, t["muted"], 700, "end", mono=True))
    for i, wd in enumerate(("Mon", "Wed", "Fri")):
        body.append(ba.text(72, y0 + (1 + 2 * i) * (cell + gap) + 12, wd, 12, t["muted"], 600, "end"))
    last_month = None
    for w in range(weeks):
        wk = start + dt.timedelta(days=7 * w)
        if wk.month != last_month and (w == 0 or wk.day <= 7):
            body.append(ba.text(x0 + w * (cell + gap), y0 - 12, wk.strftime("%b"), 12, t["muted"], 600))
            last_month = wk.month
        col = []
        for r in range(7):
            day = wk + dt.timedelta(days=r)
            if day > today:
                continue
            n = total[day.isoformat()]
            lv = level(n)
            x, y = x0 + w * (cell + gap), y0 + r * (cell + gap)
            if lv == 0:
                col.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{t["edge"]}" fill-opacity="{.06 if theme == "light" else .28}"/>')
            else:
                col.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{t["accent"]}" fill-opacity="{alphas[lv]}"><title>{n} contributions on {day.isoformat()}</title></rect>')
        body.append(f'<g class="fly" style="--dx:0px;--dy:14px;animation-delay:{w * 0.018:.2f}s">{"".join(col)}</g>')
    ly = y0 + 7 * (cell + gap) + 22
    body.append(ba.text(1000, ly + 11, "Less", 12, t["muted"], 600, "end"))
    for i in range(5):
        fill = (f'fill="{t["edge"]}" fill-opacity="{.06 if theme == "light" else .28}"' if i == 0 else f'fill="{t["accent"]}" fill-opacity="{alphas[i]}"')
        body.append(f'<rect x="{1010 + i * 19}" y="{ly}" width="{cell}" height="{cell}" rx="4" {fill}/>')
    body.append(ba.text(1112, ly + 11, "More", 12, t["muted"], 600))
    body.append(ba.text(72, ly + 11, f"Updated {today.isoformat()}", 12, t["muted"], 500))
    ba.document("contributions", theme, 332, f"{all_sum} contributions in the last year", "".join(body))


if __name__ == "__main__":
    gh = github_days(LOGIN)
    try:
        gl = gitlab_days()
    except Exception as exc:  # GitLab is optional; keep the GitHub graph
        print("GitLab skipped:", exc)
        gl = {}
    for th in ba.THEMES:
        render(th, gh, gl)
    print("github days:", len(gh), "total", sum(gh.values()), "| gitlab total", sum(gl.values()))
