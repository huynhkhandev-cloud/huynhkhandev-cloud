"""Generate the README visuals in the Ktask design language.

Frosted glass over a drifting four-blob wallpaper, one orange accent, heavy
tight type, round chips, night-blue shadows. Every image exists in a light and
a dark variant (<name>-light.svg / <name>-dark.svg) and moves only through CSS
inside the SVG, with a prefers-reduced-motion fallback.

Run:  python3 build_assets.py
Needs the lucide icon files from a Ktask checkout (LUCIDE below).
"""
import pathlib, re
from xml.sax.saxutils import escape

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "assets"
LUCIDE = pathlib.Path("/Users/hvckdtnh/Desktop/ktask/node_modules/lucide-react/dist/esm/icons")
OUT.mkdir(exist_ok=True)

W = 1200
TIGHT = 'letter-spacing="-2"'
CTA = "#d63a00"
FONT = "'Be Vietnam Pro', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
EASE = "cubic-bezier(.16,1,.3,1)"

THEMES = {
    "light": dict(wall="#e9eef8", blob=0.85, text="#111827", muted="#55637a", glass="#ffffff",
                  tint=0.55, strong=0.78, rim="#ffffff", edge="#0f172a", edge_a=0.08,
                  shadow="#1e2952", shadow_a=0.22, accent="#ff4b0b", chip=0.5),
    "dark": dict(wall="#0b0f1a", blob=0.55, text="#f8fafc", muted="#a0aec0", glass="#1e2536",
                 tint=0.55, strong=0.78, rim="#ffffff", edge="#000000", edge_a=0.45,
                 shadow="#000000", shadow_a=0.5, accent="#ff6a1a", chip=0.6),
}
TILES = {
    "green": ("#34d399", "#059669"), "blue": ("#60a5fa", "#2563eb"), "orange": ("#fb923c", "#d63a00"),
    "teal": ("#2dd4bf", "#0f766e"), "amber": ("#fbbf24", "#b45309"), "ink": ("#64748b", "#1e293b"),
}
BASE_CSS = f'''
.drift {{ animation: drift 13s ease-in-out infinite alternate; }}
@keyframes drift {{ to {{ transform: translate(70px, -42px); }} }}
.condense {{ animation: condense .9s {EASE} both; }}
@keyframes condense {{ from {{ opacity: 0; transform: translateY(40px); filter: blur(14px); }} to {{ opacity: 1; transform: none; filter: blur(0); }} }}
.ring {{ stroke-dasharray: 104; animation: ring 6s {EASE} infinite; }}
@keyframes ring {{ 0% {{ stroke-dashoffset: 104; }} 70%, 100% {{ stroke-dashoffset: 0; }} }}
.spin {{ stroke-dasharray: 26 14; animation: march 1.6s linear infinite; }}
@keyframes march {{ to {{ stroke-dashoffset: -80; }} }}
.bob {{ animation: bob 4.5s ease-in-out infinite alternate; }}
@keyframes bob {{ from {{ transform: translateY(-7px); }} to {{ transform: translateY(7px); }} }}
.burst {{ animation: burst 1s {EASE} both; }}
@keyframes burst {{ from {{ opacity: 0; transform: translate(var(--dx), var(--dy)); }} to {{ opacity: 1; transform: none; }} }}
.fly {{ animation: fly 1.1s {EASE} both; }}
@keyframes fly {{ from {{ opacity: 0; transform: translate(var(--dx), var(--dy)); }} to {{ opacity: 1; transform: none; }} }}
.wire {{ stroke-dasharray: 10 8; animation: flow .7s linear infinite; }}
@keyframes flow {{ to {{ stroke-dashoffset: -18; }} }}
.pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
@keyframes pulse {{ 50% {{ opacity: .25; }} }}
.blink {{ animation: blink 1.1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
.glint {{ animation: glint 8s ease-in-out infinite; }}
@keyframes glint {{ 0%, 55% {{ transform: translateX(-400px); }} 85%, 100% {{ transform: translateX(1500px); }} }}
'''


def lucide(name, x, y, size, color="#fff", width=1.9):
    source = (LUCIDE / f"{name}.mjs").read_text()
    shapes = []
    for tag, attrs in re.findall(r'\[\s*"(\w+)",\s*\{(.*?)\}\s*\]', source, re.S):
        pairs = re.findall(r'(\w+):\s*"([^"]*)"', attrs)
        body = " ".join(f'{k}="{v}"' for k, v in pairs if k != "key")
        shapes.append(f"<{tag} {body}/>")
    if not shapes:
        raise ValueError(name)
    return (f'<g transform="translate({x} {y}) scale({size / 24})" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{"".join(shapes)}</g>')


def text(x, y, content, size, color, weight=400, anchor="start", extra="", mono=False):
    fam = f' font-family="{MONO}"' if mono else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}"{fam} {extra}>{escape(content)}</text>')


def glass(x, y, w, h, r, t, strong=False, extra=""):
    alpha = t["strong"] if strong else t["tint"]
    return (f'<g {extra}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t["glass"]}" '
            f'fill-opacity="{alpha}" filter="url(#shadow)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#sheen)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{t["edge"]}" stroke-opacity="{t["edge_a"]}"/>'
            f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" rx="{max(r - 1, 0)}" fill="none" stroke="url(#rim)"/></g>')


def tile(x, y, size, hue, icon):
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * .28}" fill="url(#tile-{hue})"/>'
            f'<rect x="{x + 1}" y="{y + 1}" width="{size - 2}" height="{size - 2}" rx="{size * .28 - 1}" fill="none" stroke="#fff" stroke-opacity=".35"/>'
            + lucide(icon, x + size * .24, y + size * .24, size * .52))


def chip(x, y, label, t, size=14, h=34):
    w = int(len(label) * size * 0.6 + 30)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{t["glass"]}" fill-opacity="{t["chip"]}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="none" stroke="{t["edge"]}" stroke-opacity="{t["edge_a"] + .04}"/>'
            f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="{h/2-1}" fill="none" stroke="url(#rim)"/>'
            + text(x + w / 2, y + h / 2 + size * .36, label, size, t["text"], 700, "middle")), w


def wrap(s, n):
    out, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > n:
            out.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    out.append(cur)
    return out


def wallpaper(t, height):
    blobs = [("#ff6a1a", 1010, 40, 430, 300, -18, 13), ("#ffb547", 40, height * .62, 380, 260, 24, 17),
             ("#2f7cf6", 920, height * .98, 420, 300, 12, 15), ("#14b8a6", 330, 30, 270, 190, -32, 19)]
    parts = [f'<rect width="{W}" height="{height}" fill="{t["wall"]}"/>']
    for i, (color, cx, cy, rx, ry, turn, secs) in enumerate(blobs):
        parts.append(f'<g class="drift" style="animation-duration:{secs}s;animation-direction:{"alternate-reverse" if i % 2 else "alternate"}" opacity="{t["blob"]}">'
                     f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({turn} {cx} {cy})" fill="url(#blob{i})"/></g>')
    grads = "".join(f'<radialGradient id="blob{i}"><stop offset="0" stop-color="{b[0]}"/><stop offset=".45" stop-color="{b[0]}" stop-opacity=".6"/><stop offset="1" stop-color="{b[0]}" stop-opacity="0"/></radialGradient>' for i, b in enumerate(blobs))
    return grads, "".join(parts)


def document(name, theme, height, label, body, css="", defs=""):
    t = THEMES[theme]
    blob_defs, wall = wallpaper(t, height)
    tiles = "".join(f'<linearGradient id="tile-{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' for k, (a, b) in TILES.items())
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>
text {{ font-family: {FONT}; }}
{BASE_CSS}{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<defs>
{blob_defs}{tiles}
<linearGradient id="sheen" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{.28 if theme == "light" else .1}"/><stop offset=".42" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["rim"]}" stop-opacity="{.95 if theme == "light" else .28}"/><stop offset=".35" stop-color="{t["rim"]}" stop-opacity=".08"/><stop offset="1" stop-color="{t["rim"]}" stop-opacity="{.4 if theme == "light" else .08}"/></linearGradient>
<linearGradient id="ink" x1="0" y1="0" x2="1" y2="0"><stop offset=".1" stop-color="#ff4b0b"/><stop offset=".45" stop-color="#ff8a1f"/><stop offset="1" stop-color="#2f7cf6"/></linearGradient>
<filter id="shadow" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="18" stdDeviation="20" flood-color="{t["shadow"]}" flood-opacity="{t["shadow_a"]}"/></filter>
<clipPath id="frame"><rect width="{W}" height="{height}" rx="36"/></clipPath>
{defs}
</defs>
<g clip-path="url(#frame)">{wall}{body}</g>
</svg>
'''
    (OUT / f"{name}-{theme}.svg").write_text(svg)


# ------------------------------------------------------------------ banner
def banner(theme):
    t = THEMES[theme]
    body = [glass(40, 30, 330, 58, 29, t, True),
            '<circle cx="72" cy="59" r="18" fill="none" stroke="url(#ink)" stroke-width="2.5" class="ring" transform="rotate(-90 72 59)"/>',
            '<circle cx="72" cy="59" r="12" fill="#ff4b0b"/>',
            text(72, 64, "K", 14, "#fff", 800, "middle"),
            text(100, 57, "Huynh Van Chi Khan", 19, t["text"], 800), text(100, 75, "Full-Stack Developer", 12, t["muted"], 600)]
    body += [glass(380, 124, 440, 46, 23, t, True),
             '<rect x="380" y="124" width="440" height="46" rx="23" fill="none" stroke="url(#ink)" stroke-width="2" class="spin"/>',
             text(600, 153, "Back-end first. Full-stack when it counts.", 17, t["text"], 700, "middle")]
    body += [f'<g class="condense" style="animation-delay:.1s">{text(600, 255, "I build SaaS that", 70, t["text"], 800, "middle", TIGHT)}</g>',
             f'<g class="condense" style="animation-delay:.34s">{text(600, 335, "holds up in production.", 70, "url(#ink)", 800, "middle", TIGHT)}</g>',
             f'<g class="condense" style="animation-delay:.6s">{text(600, 388, "Multi-tenant SaaS, APIs, auth, billing and data pipelines. Ho Chi Minh City.", 21, t["muted"], 500, "middle")}</g>',
             f'<g class="condense" style="animation-delay:.8s"><rect x="430" y="420" width="170" height="48" rx="24" fill="{CTA}" filter="url(#shadow)"/>'
             + text(515, 450, "See my products", 17, "#fff", 700, "middle")
             + glass(612, 420, 158, 48, 24, t) + text(691, 450, "Say hello", 17, t["text"], 700, "middle") + "</g>"]
    notes = [(34, 190, "list-checks", "orange", "Ktask", "is live", 260, 60),
             (930, 118, "shield-check", "blue", "KAuth", "is live", -260, 90),
             (50, 392, "circle-check", "green", "558 tests", "in one product", 250, -110),
             (914, 392, "plug", "teal", "MCP tools", "for AI clients", -250, -110)]
    for i, (x, y, icon, hue, top, bottom, dx, dy) in enumerate(notes):
        body.append(f'<g class="burst" style="--dx:{dx}px;--dy:{dy}px;animation-delay:{1 + i * .18}s"><g class="bob" style="animation-delay:-{i * 1.1}s">'
                    + glass(x, y, 236, 78, 22, t, True) + tile(x + 16, y + 18, 42, hue, icon)
                    + text(x + 72, y + 36, top, 17, t["text"], 700) + text(x + 72, y + 60, bottom, 15, t["muted"], 500) + "</g></g>")
    document("banner", theme, 500, "Huynh Van Chi Khan: I build SaaS that holds up in production", "".join(body))


# ------------------------------------------------------------------ terminal
def terminal(theme):
    t = THEMES[theme]
    A, M, T = t["accent"], t["muted"], t["text"]
    def ln(y, parts):
        return f'<text y="{y}" font-size="20" font-family="{MONO}" xml:space="preserve">' + "".join(
            f'<tspan x="{70 if i == 0 else ""}" fill="{c}">{escape(s)}</tspan>'.replace('x=""', "") for i, (s, c) in enumerate(parts)) + "</text>"
    rows = [
        [("$ ", A), ("whoami", T)],
        [("huynh-van-chi-khan", T)],
        None,
        [("$ ", A), ("cat profile.json", T)],
        [("{", M)],
        [('  "role"', T), (": ", M), ('"Full-Stack Developer"', A), (",", M)],
        [('  "focus"', T), (": [", M), ('"multi-tenant SaaS"', A), (", ", M), ('"REST APIs"', A), (", ", M), ('"auth & billing"', A), (", ", M), ('"data pipelines"', A), ("],", M)],
        [('  "stack"', T), (": [", M), ('"TypeScript"', A), (", ", M), ('"NestJS"', A), (", ", M), ('"React / Next.js"', A), (", ", M), ('"PostgreSQL"', A), (",", M)],
        [("            ", M), ('"MongoDB"', A), (", ", M), ('"Redis"', A), (", ", M), ('"Docker"', A), ("],", M)],
        [('  "shipping"', T), (": [", M), ('"Ktask"', A), (", ", M), ('"KAuth"', A), (", ", M), ('"KConnect"', A), ("],", M)],
        [('  "works_with_ai"', T), (": ", M), ("true", A), (",", M)],
        [('  "location"', T), (": ", M), ('"Ho Chi Minh City, VN"', A)],
        [("}", M)],
    ]
    body = [glass(40, 30, 1120, 520, 26, t, True)]
    for j, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        body.append(f'<circle cx="{74 + j * 22}" cy="64" r="6.5" fill="{c}"/>')
    body.append(text(600, 69, "khan@kworks: ~/profile", 14, M, 700, "middle"))
    y = 128
    for r in rows:
        if r:
            body.append(ln(y, r))
        y += 30
    body.append(f'<text x="70" y="{y + 14}" font-size="20" font-family="{MONO}" fill="{A}">$ </text><rect class="blink" x="92" y="{y - 4}" width="11" height="22" fill="{T}"/>')
    document("terminal", theme, 580, "Terminal showing a short profile of Huynh Van Chi Khan", "".join(body))


# ------------------------------------------------------------------ metrics
def metrics(theme):
    t = THEMES[theme]
    items = [("3", "products live: Ktask, KAuth and the Kworks site", "rocket", "orange"),
             ("558", "automated tests in the Data Warehouse SaaS", "flask-conical", "green"),
             ("5", "data source types: PostgreSQL, HTTP, CSV, Excel, JSON", "database", "blue"),
             ("6", "products built across work and personal projects", "layers", "teal")]
    body = []
    for i, (num, lab, icon, hue) in enumerate(items):
        x = 40 + i * 284
        body.append(f'<g class="fly" style="--dx:0px;--dy:50px;animation-delay:{i * .1}s">' + glass(x, 24, 267, 168, 26, t)
                    + f'<g class="bob" style="animation-delay:-{i * .8}s">{tile(x + 22, 44, 46, hue, icon)}</g>'
                    + text(x + 84, 88, num, 52, t["text"], 800, extra='letter-spacing="-1.5"')
                    + "".join(text(x + 24, 132 + j * 21, ln, 14, t["muted"], 500) for j, ln in enumerate(wrap(lab, 30)[:2])) + "</g>")
    document("metrics", theme, 216, "Key numbers", "".join(body))


# ------------------------------------------------------------------ stack
GROUPS = [
 ("Languages", "braces", "blue", ["TypeScript", "JavaScript", "Python", "SQL", "C#", "Java", "Kotlin"]),
 ("Backend", "server", "orange", ["Node.js", "NestJS", "REST", "Socket.IO", "BullMQ", "Spring Boot", ".NET"]),
 ("Frontend", "layout-dashboard", "teal", ["React", "Next.js", "Vite", "Tailwind CSS", "Zustand", "TanStack Query"]),
 ("Data", "database", "green", ["PostgreSQL", "MongoDB", "MySQL", "SQL Server", "Redis"]),
 ("Auth & Security", "shield-check", "amber", ["JWT", "OAuth 2.1 / OIDC", "WebAuthn", "Argon2id", "Rate limiting"]),
 ("AI & Coding Assistants", "sparkles", "orange", ["Claude Code", "Cursor", "GitHub Copilot", "OpenAI Codex", "ChatGPT"]),
 ("AI in Products", "bot", "teal", ["MCP servers", "AI agents", "LLM integration", "AI quotas & guardrails"]),
 ("DevOps & Cloud", "container", "ink", ["Docker", "Git", "GitHub Actions", "Jenkins", "AWS", "Azure", "nginx"]),
]


def stack(theme):
    t = THEMES[theme]
    H = 40 + len(GROUPS) * 66 + 16
    body = [glass(40, 20, 1120, H - 20, 28, t)]
    for i, (name, icon, hue, items) in enumerate(GROUPS):
        y = 44 + i * 66
        body.append(f'<g class="fly" style="--dx:-40px;--dy:0px;animation-delay:{i * .07}s">' + tile(72, y, 44, hue, icon)
                    + text(132, y + 29, name, 16, t["text"], 800))
        x = 360
        for it in items:
            c, w = chip(x, y + 5, it, t)
            body.append(c)
            x += w + 10
        body.append("</g>")
    document("stack", theme, H + 20, "Technology stack grouped by area", "".join(body))


# ------------------------------------------------------------------ experience
def experience(theme):
    t = THEMES[theme]
    jobs = [
        ("OCT 2025 – PRESENT", "Junior Full-Stack Developer", "Mebisoft Joint Stock Company", "briefcase", "orange", [
            "Data Warehouse SaaS: multi-tenant APIs with JWT and OIDC, a PostgreSQL job queue, a sandboxed Python runner, Polar billing, and MCP tools for AI clients.",
            "Customer Data Platform: connector syncs, segments, a webhook inbox with reconciliation, masked personal data, and quota metering.",
            "Earlier: Azure Data Factory and Databricks pipelines, and C#/.NET integrations with Microsoft Graph, Entra ID, IoT Hub, and SharePoint."]),
        ("MAY 2025 – AUG 2025", "Cloud Engineering Intern", "Amazon Web Services Vietnam · First Cloud Journey", "cloud", "amber", [
            "Built a Spring Boot and MySQL RDS backend with a React front end on S3.",
            "Set up AWS Backup, Lambda, Systems Manager, Config, CloudWatch, and SNS for recovery and compliance alerts."]),
        ("AUG 2021 – OCT 2025", "Information Technology Engineer", "HUTECH University · Software Engineering", "graduation-cap", "blue", []),
    ]
    body, y, tiles_y = [], 24, []
    cards = []
    for date, role, org, icon, hue, bullets in jobs:
        lines = [(k, ln) for bl in bullets for k, ln in enumerate(wrap(bl, 104))]
        h = 120 + (len(lines) * 24 + len(bullets) * 6 if bullets else 0) + (14 if bullets else 0)
        cards.append((y, h, date, role, org, icon, hue, bullets))
        tiles_y.append(y + 30)
        y += h + 20
    total = y + 4
    body.append(f'<line x1="98" y1="{tiles_y[0] + 30}" x2="98" y2="{tiles_y[-1]}" stroke="{t["accent"]}" stroke-width="2.5" stroke-linecap="round" class="wire" opacity=".8"/>')
    for i, (cy, h, date, role, org, icon, hue, bullets) in enumerate(cards):
        g = f'<g class="fly" style="--dx:0px;--dy:50px;animation-delay:{i * .14}s">' + glass(40, cy, 1120, h, 28, t, i == 0)
        g += tile(68, cy + 30, 60, hue, icon)
        g += text(156, cy + 40, date, 13, t["accent"], 700, mono=True, extra='letter-spacing="1.5"')
        g += text(156, cy + 72, role, 26, t["text"], 800, extra='letter-spacing="-.5"')
        g += text(156, cy + 98, org, 16, t["muted"], 500)
        yy = cy + 132
        for bl in bullets:
            for k, ln in enumerate(wrap(bl, 104)):
                if k == 0:
                    g += f'<circle cx="168" cy="{yy - 5}" r="3" fill="{t["accent"]}"/>'
                g += text(184, yy, ln, 16, t["text"], 500)
                yy += 24
            yy += 6
        body.append(g + "</g>")
    document("experience", theme, total, "Timeline: Mebisoft (Oct 2025 to present), AWS First Cloud Journey (May to Aug 2025), HUTECH University (2021 to 2025)", "".join(body))


# ------------------------------------------------------------------ project cards
def card(name, theme, title, tag, status, live, desc, techs, url, icon, hue):
    t = THEMES[theme]
    body = [glass(40, 20, 1120, 242, 28, t, True), tile(68, 46, 64, hue, icon),
            text(152, 82, title, 34, t["text"], 800, extra='letter-spacing="-1"'), text(152, 110, tag, 16, t["muted"], 500)]
    scol = "#10b981" if live else t["accent"]
    sw = int(len(status) * 9.6 + 50)
    sx = 1160 - sw - 28
    body.append(f'<rect x="{sx}" y="44" width="{sw}" height="34" rx="17" fill="{scol}" fill-opacity=".14" stroke="{scol}" stroke-opacity=".7"/>')
    body.append(f'<circle cx="{sx + 20}" cy="61" r="5" fill="{scol}"' + (' class="pulse"' if live else "") + "/>")
    body.append(text(sx + 34, 66, status, 13, t["text"], 800, extra='letter-spacing="1"'))
    for j, ln in enumerate(wrap(desc, 112)[:2]):
        body.append(text(68, 158 + j * 25, ln, 18, t["text"], 500))
    x = 68
    for it in techs:
        c, w = chip(x, 208, it, t, 13, 30)
        body.append(c)
        x += w + 8
    if url:
        body.append(text(1132, 229, url + "  →", 16, t["accent"], 700, "end", mono=True))
    document(name, theme, 282, f"{title}: {tag}", "".join(body))


# ------------------------------------------------------------------ now
def now(theme):
    t = THEMES[theme]
    cols = [("Working on", "at Mebisoft", "briefcase", "orange", ["Data Warehouse SaaS", "Customer Data Platform", "MCP tools for AI clients"]),
            ("Building", "on my own time", "messages-square", "blue", ["KConnect customer care", "SLA clocks and routing", "Zalo and Facebook channels"]),
            ("Running", "in production", "rocket", "green", ["Ktask · tasks.kwork.io.vn", "KAuth · auth.kwork.io.vn", "Kworks · kwork.io.vn"])]
    body = []
    for i, (head, sub, icon, hue, items) in enumerate(cols):
        x = 40 + i * 380
        body.append(f'<g class="fly" style="--dx:0px;--dy:50px;animation-delay:{i * .12}s">' + glass(x, 24, 360, 220, 28, t, i == 0)
                    + f'<g class="bob" style="animation-delay:-{i * 1.2}s">{tile(x + 24, 46, 50, hue, icon)}</g>'
                    + text(x + 92, 72, head, 24, t["text"], 800, extra='letter-spacing="-.5"') + text(x + 92, 96, sub, 15, t["muted"], 500)
                    + "".join(f'<circle cx="{x + 32}" cy="{144 + j * 30}" r="4.5" fill="{t["accent"]}"' + (f' class="pulse" style="animation-delay:-{j * .5}s"' if j == 0 else "") + "/>"
                              + text(x + 48, 150 + j * 30, it, 16, t["text"], 600) for j, it in enumerate(items)) + "</g>")
    document("now", theme, 268, "Working on the Data Warehouse SaaS and CDP, building KConnect, running Ktask, KAuth and Kworks", "".join(body))


# ------------------------------------------------------------------ workflow
def workflow(theme):
    t = THEMES[theme]
    steps = [("Understand", "Read the problem and ask the awkward questions first.", "search", "blue"),
             ("Plan", "Small tasks with clear acceptance checks.", "list-todo", "teal"),
             ("Build with AI", "AI drafts. I design, read and own every line.", "sparkles", "orange"),
             ("Verify", "Unit and integration tests, review, security checks.", "flask-conical", "amber"),
             ("Ship", "CI, containers, then watch it in production.", "rocket", "green")]
    body = [f'<line x1="150" y1="64" x2="1050" y2="64" stroke="{t["accent"]}" stroke-width="2.5" stroke-linecap="round" class="wire" opacity=".5"/>']
    for i, (name, desc, icon, hue) in enumerate(steps):
        x = 40 + i * 228
        body.append(f'<g class="fly" style="--dx:0px;--dy:60px;animation-delay:{i * .1}s">' + glass(x, 40, 208, 226, 26, t, i == 2)
                    + f'<g class="bob" style="animation-delay:-{i * .9}s">{tile(x + 22, 62, 52, hue, icon)}</g>'
                    + text(x + 186, 84, f"0{i + 1}", 14, t["muted"], 700, "end", mono=True)
                    + text(x + 22, 150, name, 21, t["text"], 800, extra='letter-spacing="-.5"')
                    + "".join(text(x + 22, 178 + j * 22, ln, 14, t["muted"], 500) for j, ln in enumerate(wrap(desc, 24)[:4])) + "</g>")
    document("workflow", theme, 290, "Workflow: understand, plan, build with AI, verify, ship", "".join(body))


# ------------------------------------------------------------------ highlights
def highlights(theme):
    t = THEMES[theme]
    cells = [
        (40, 24, 737, "layers", "blue", "Tenant isolation", "Every query is scoped to a workspace, and isolation is proven with PostgreSQL integration tests, not assumed.", 66, -420, 90),
        (793, 24, 367, "refresh-cw", "orange", "Replay-safe billing", "A signed webhook inbox with reconciliation, so a repeated callback never corrupts a plan.", 34, 380, 60),
        (40, 254, 367, "bot", "teal", "Retry-safe AI writes", "MCP writes reserve identities first, so a retry never creates a duplicate.", 34, -360, 120),
        (423, 254, 737, "shield-check", "green", "Safe connectors", "Outbound sockets are pinned to approved addresses and reads are bounded, which keeps SSRF and runaway imports out.", 66, 440, 100),
        (40, 484, 552, "gauge", "amber", "Quota-aware AI", "Over-quota requests are refused before they reach the model, and retries are counted once.", 46, -300, 200),
        (608, 484, 552, "lock-keyhole", "ink", "Serious sign-in", "OpenID Connect with PKCE, passkeys, TOTP, Argon2id, and step-up checks for sensitive actions.", 46, 300, 200),
    ]
    body = []
    for i, (x, y, w, icon, hue, title, desc, n, dx, dy) in enumerate(cells):
        body.append(f'<g class="fly" style="--dx:{dx}px;--dy:{dy}px;animation-delay:{i * .12}s">' + glass(x, y, w, 214, 28, t)
                    + f'<g class="bob" style="animation-delay:-{i * .7}s">{tile(x + 28, y + 26, 52, hue, icon)}</g>'
                    + text(x + 28, y + 118, title, 23, t["text"], 800, extra='letter-spacing="-.5"')
                    + "".join(text(x + 28, y + 148 + j * 24, ln, 16, t["muted"], 500) for j, ln in enumerate(wrap(desc, n)[:3])) + "</g>")
    document("highlights", theme, 724, "Engineering highlights: tenant isolation, billing, AI writes, connectors, quotas, sign-in", "".join(body))


# ------------------------------------------------------------------ pipeline
def pipeline(theme):
    t = THEMES[theme]
    nodes = [("Sources", "PostgreSQL · HTTP", "CSV · Excel · JSON", "database", "blue"),
             ("Ingestion", "Scheduler, queue,", "workers", "workflow", "teal"),
             ("Bronze", "Raw data, published", "atomically", "layers", "orange"),
             ("Silver", "Cleaned and", "validated", "shield-check", "ink"),
             ("Gold", "Reporting-ready", "metrics", "gauge", "amber"),
             ("Consumers", "Dashboard, Power BI,", "MCP clients", "plug", "green")]
    xs = [40 + i * 192 for i in range(6)]
    body = [text(40, 62, "DATA WAREHOUSE SAAS · HOW A FILE BECOMES A REPORT", 14, t["muted"], 700, mono=True, extra='letter-spacing="2"')]
    for i in range(5):
        body.append(f'<line x1="{xs[i] + 160}" y1="170" x2="{xs[i + 1]}" y2="170" stroke="{t["accent"]}" stroke-width="3" class="wire"/>')
    for i, ((title, a, b, icon, hue), x) in enumerate(zip(nodes, xs)):
        body.append(f'<g class="fly" style="--dx:0px;--dy:50px;animation-delay:{i * .1}s">' + glass(x, 96, 160, 150, 24, t, True)
                    + tile(x + 16, 112, 44, hue, icon) + text(x + 16, 186, title, 19, t["text"], 800)
                    + text(x + 16, 208, a, 13, t["muted"], 500) + text(x + 16, 226, b, 13, t["muted"], 500) + "</g>")
    body.append(text(40, 296, "Runs on PostgreSQL with a sandboxed Python runner. Every step is tenant-scoped, audited and metered against the plan.", 16, t["text"], 500))
    body.append(text(40, 322, "Verified end to end: one Excel upload gives the same monthly revenue figures in two isolated tenants.", 16, t["muted"], 500))
    document("pipeline", theme, 360, "Data Warehouse pipeline: sources, ingestion, Bronze, Silver, Gold, consumers", "".join(body))


# ------------------------------------------------------------------ footer
LETS = "Let's build"


def footer(theme):
    t = THEMES[theme]
    body = [glass(400, 40, 400, 46, 23, t, True),
            '<rect x="400" y="40" width="400" height="46" rx="23" fill="none" stroke="url(#ink)" stroke-width="2" class="spin"/>',
            text(600, 69, "Open to full-stack and back-end roles", 17, t["text"], 700, "middle"),
            f'<g class="condense">{text(600, 170, LETS, 64, t["text"], 800, "middle", TIGHT)}</g>',
            f'<g class="condense" style="animation-delay:.25s">{text(600, 240, "something solid.", 64, "url(#ink)", 800, "middle", TIGHT)}</g>']
    document("footer", theme, 290, "Let's build something solid", "".join(body))


def main():
    for f in OUT.glob('*.svg'):
        if not f.name.startswith('contributions'):
            f.unlink()
    for th in THEMES:
        banner(th); terminal(th); metrics(th); stack(th); experience(th); now(th); workflow(th); highlights(th); pipeline(th); footer(th)
        card("card-ktask", th, "Ktask", "Project and delivery management for software teams", "LIVE", True,
             "Multi-workspace backlog, boards, sprints, wiki, test management and KPI/OKR, with real-time updates, background jobs, and AI assists that only propose changes.",
             ["NestJS", "React 19", "MongoDB", "Redis", "Socket.IO", "BullMQ"], "tasks.kwork.io.vn", "list-checks", "orange")
        card("card-kauth", th, "KAuth", "Single sign-on and identity provider (K-SSO)", "LIVE", True,
             "A self-hosted OpenID Connect provider with OAuth 2.1 and PKCE, passkeys, TOTP, organizations, billing, and a full audit trail.",
             ["NestJS", "OIDC", "WebAuthn", "MongoDB", "React 19", "Docker"], "auth.kwork.io.vn", "shield-check", "blue")
        card("card-kconnect", th, "KConnect", "Multi-tenant customer care platform", "IN DEVELOPMENT", False,
             "Web chat, email, Facebook and Zalo in one ticket inbox, with SLA clocks, skill-based routing, automation rules and strict tenant isolation.",
             ["NestJS", "Next.js 16", "MongoDB", "Redis", "Socket.IO", "Zalo OA"], "", "messages-square", "teal")

    (OUT / "divider.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 20" width="100%" role="presentation" aria-hidden="true">
    <style>.dot {{ animation: run 9s {EASE} infinite alternate; }} @keyframes run {{ from {{ transform: translateX(0); }} to {{ transform: translateX(1100px); }} }} @media (prefers-reduced-motion: reduce) {{ .dot {{ animation: none; }} }}</style>
    <defs><linearGradient id="d" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff4b0b" stop-opacity="0"/><stop offset=".3" stop-color="#ff4b0b"/><stop offset=".6" stop-color="#ff8a1f"/><stop offset="1" stop-color="#2f7cf6" stop-opacity="0"/></linearGradient></defs>
    <rect x="0" y="9" width="1200" height="3" rx="1.5" fill="url(#d)" opacity=".8"/>
    <circle class="dot" cx="50" cy="10.5" r="5" fill="#ff6a1a"/></svg>
    ''')

    # ---- README: wrap themed images in <picture>
    THEMED = {p.name[:-10] for p in OUT.glob("*-light.svg")}
    readme = HERE / "README.md"
    src = readme.read_text()
    def pic(m):
        name, rest = m.group(1), m.group(2)
        if name not in THEMED:
            return m.group(0)
        return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
                f'<img src="assets/{name}-light.svg"{rest}></picture>')
    src = re.sub(r'<img src="assets/([a-z-]+)\.svg"([^>]*)>', pic, src)
    readme.write_text(src)
    print(sorted(p.name for p in OUT.iterdir()))


if __name__ == '__main__':
    main()
