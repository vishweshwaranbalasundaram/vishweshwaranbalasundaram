#!/usr/bin/env python3
"""Minecraft-style cards for the GitHub profile README.

Everything is drawn as plain SVG rectangles (a built-in 5x7 pixel font and
isometric blocks), so the images never depend on a third-party image host.

  python scripts/mc_cards.py --static    # banner, blocks, tech inventory, footer
  python scripts/mc_cards.py --dynamic   # stats + daily status (run daily by CI)
  python scripts/mc_cards.py --dynamic --sample   # offline preview numbers

Dynamic data sources (all public):
  * LeetCode solved counts: https://leetcode.com/graphql
  * GitHub stars, repos, followers and recent activity: GitHub REST API
If a source fails, the last good values in assets/mc/stats.json are kept.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import urllib.request
from pathlib import Path

GH_USER = os.environ.get("GH_USER", "vishweshwaranbalasundaram")
LC_USER = os.environ.get("LC_USER", "VISHWESHWARANV")
NOW_BUILDING = os.environ.get("NOW_BUILDING", "FRESHCAST ON ESP32-CAM")

OUT = Path(__file__).resolve().parent.parent / "assets" / "mc"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))

# ---------------------------------------------------------------- palette
SKY_TOP, SKY_MID, SKY_BOT = "#070B1F", "#151A48", "#3A1F6E"
GRASS = ["#5C9E31", "#6DB33B", "#4F8A2A", "#7CC242"]
DIRT = ["#866043", "#6C4A30", "#9B7653", "#79553A"]
STONE = ["#7F7F7F", "#6E6E6E", "#8F8F8F", "#777777"]
PLANK = ["#A0794B", "#8E6A40", "#B4895A", "#96703F"]
TIP_BG, TIP_B1, TIP_B2 = "#100318", "#5000FF", "#28007F"
XP = "#80FF20"
TEXT = "#F5F5F5"
SHADOW = "#3F3F3F"

# ---------------------------------------------------------------- pixel font (5 wide, 7 tall)
_F = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["111", "010", "010", "010", "010", "010", "111"],
    "J": ["00111", "00001", "00001", "00001", "10001", "10001", "01110"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    ".": ["0", "0", "0", "0", "0", "0", "1"],
    ",": ["00", "00", "00", "00", "00", "01", "10"],
    ":": ["0", "1", "0", "0", "0", "1", "0"],
    "!": ["1", "1", "1", "1", "1", "0", "1"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    "-": ["000", "000", "000", "111", "000", "000", "000"],
    "+": ["000", "000", "010", "111", "010", "000", "000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "'": ["1", "1", "0", "0", "0", "0", "0"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "#": ["01010", "11111", "01010", "01010", "01010", "11111", "01010"],
    "(": ["01", "10", "10", "10", "10", "10", "01"],
    ")": ["10", "01", "01", "01", "01", "01", "10"],
    "*": ["00000", "10101", "01110", "11111", "01110", "10101", "00000"],
    "|": ["1", "1", "1", "1", "1", "1", "1"],
    "@": ["01110", "10001", "10111", "10101", "10111", "10000", "01111"],
    "<": ["00010", "00100", "01000", "10000", "01000", "00100", "00010"],
    ">": ["01000", "00100", "00010", "00001", "00010", "00100", "01000"],
    "[": ["11", "10", "10", "10", "10", "10", "11"],
    "]": ["11", "01", "01", "01", "01", "01", "11"],
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}


def text_width(s: str, scale: int) -> int:
    w = 0
    for ch in s.upper():
        g = _F.get(ch, _F["?"])
        w += (len(g[0]) + 1) * scale
    return max(0, w - scale)


def text_path(s: str, x: float, y: float, scale: int) -> str:
    """Path data for pixel text whose top-left corner is (x, y)."""
    d = []
    cx = x
    for ch in s.upper():
        g = _F.get(ch, _F["?"])
        for r, row in enumerate(g):
            c = 0
            while c < len(row):
                if row[c] == "1":
                    run = 1
                    while c + run < len(row) and row[c + run] == "1":
                        run += 1
                    d.append(f"M{cx + c * scale:g} {y + r * scale:g}h{run * scale}v{scale}h{-run * scale}z")
                    c += run
                else:
                    c += 1
        cx += (len(g[0]) + 1) * scale
    return "".join(d)


def mc_text(s, x, y, scale, fill=TEXT, shadow=SHADOW, anchor="start", extra=""):
    """Minecraft-style text: a darker copy offset one pixel down-right."""
    if anchor == "middle":
        x -= text_width(s, scale) / 2
    elif anchor == "end":
        x -= text_width(s, scale)
    out = []
    if shadow:
        out.append(f'<path d="{text_path(s, x + scale, y + scale, scale)}" fill="{shadow}"/>')
    out.append(f'<path d="{text_path(s, x, y, scale)}" fill="{fill}" {extra}/>')
    return "".join(out)


def svg_open(w, h, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{label}" shape-rendering="crispEdges"><title>{label}</title>')


# ---------------------------------------------------------------- isometric blocks
def _noise(n, palette, rng):
    return [[rng.choice(palette) for _ in range(n)] for _ in range(n)]


def face_grid(grid, ox, oy, ux, uy, vx, vy):
    n = len(grid)
    a, b, c, d = ux / n, uy / n, vx / n, vy / n
    rects = "".join(
        f'<rect x="{i}" y="{j}" width="1.04" height="1.04" fill="{grid[j][i]}"/>'
        for j in range(n) for i in range(n)
    )
    return f'<g transform="matrix({a:.4f} {b:.4f} {c:.4f} {d:.4f} {ox:.2f} {oy:.2f})">{rects}</g>'


def block_textures(kind, rng, n=8):
    if kind == "grass":
        top = _noise(n, GRASS, rng)
        side = _noise(n, DIRT, rng)
        for i in range(n):
            side[0][i] = rng.choice(GRASS)
            if rng.random() < 0.55:
                side[1][i] = rng.choice(GRASS)
        return top, side
    if kind in ("diamond", "emerald", "gold", "redstone", "amethyst", "lapis"):
        ore = {
            "diamond": ["#4AEDD9", "#2CC9B7", "#A1FBE8"],
            "emerald": ["#17DD62", "#0FA146", "#7CF5A8"],
            "gold": ["#FCEE4B", "#D8AF29", "#FFF7A6"],
            "redstone": ["#FF2A1F", "#AA0F0A", "#FF7B6B"],
            "amethyst": ["#A66BE8", "#7A3FC4", "#CFA8FF"],
            "lapis": ["#3F6FE0", "#1F3FA8", "#8AB0FF"],
        }[kind]
        top, side = _noise(n, STONE, rng), _noise(n, STONE, rng)
        for g in (top, side):
            for _ in range(3):
                x, y = rng.randrange(n - 1), rng.randrange(n - 1)
                g[y][x] = ore[0]
                g[y][x + 1] = ore[1]
                g[y + 1][x] = ore[2]
        return top, side
    if kind == "bookshelf":
        top = _noise(n, PLANK, rng)
        books = ["#B02E26", "#3C44AA", "#5E7C16", "#F9801D", "#8932B8", "#D8D8D8"]
        side = [[rng.choice(PLANK) for _ in range(n)] for _ in range(n)]
        for row in (1, 2, 3, 5, 6):
            for i in range(1, n - 1):
                side[row][i] = books[(i + row * 3) % len(books)]
        return top, side
    if kind == "crafting":
        top = [[PLANK[(i + j) % 4] for i in range(n)] for j in range(n)]
        for i in range(n):
            top[0][i] = top[n - 1][i] = top[i][0] = top[i][n - 1] = "#6B4A2B"
        side = _noise(n, PLANK, rng)
        for i in range(n):
            side[0][i] = "#6B4A2B"
        side[3][2] = side[3][3] = side[4][2] = "#A7A7A7"
        side[3][5] = side[4][5] = side[4][6] = "#5A3A1E"
        return top, side
    if kind == "tnt":
        top = [["#DB2F22" if (i + j) % 3 else "#F2F2F2" for i in range(n)] for j in range(n)]
        side = [["#DB2F22" for _ in range(n)] for _ in range(n)]
        for i in range(n):
            side[3][i] = side[4][i] = "#F2F2F2"
        side[3][2] = side[3][3] = side[3][5] = side[4][4] = "#222222"
        return top, side
    raise ValueError(kind)


def iso_block(kind, cx, top_y, s, seed=1):
    """Isometric block whose top vertex sits at (cx, top_y) with edge length s."""
    rng = random.Random(seed)
    top, side = block_textures(kind, rng)
    right = [row[:] for row in side]
    ux, uy = s * 0.866, s * 0.5
    vx, vy = -s * 0.866, s * 0.5
    wx, wy = 0, s
    parts = [
        face_grid(top, cx, top_y, ux, uy, vx, vy),
        # left face starts at T+v, spanned by u and w
        face_grid(side, cx + vx, top_y + vy, ux, uy, wx, wy),
        f'<polygon points="{cx + vx:.1f},{top_y + vy:.1f} {cx:.1f},{top_y + 2 * vy:.1f} {cx:.1f},{top_y + 2 * vy + s:.1f} {cx + vx:.1f},{top_y + vy + s:.1f}" fill="#000" fill-opacity=".22"/>',
        # right face starts at T+u, spanned by v and w
        face_grid(right, cx + ux, top_y + uy, vx, vy, wx, wy),
        f'<polygon points="{cx + ux:.1f},{top_y + uy:.1f} {cx:.1f},{top_y + 2 * uy:.1f} {cx:.1f},{top_y + 2 * uy + s:.1f} {cx + ux:.1f},{top_y + uy + s:.1f}" fill="#000" fill-opacity=".40"/>',
    ]
    return "".join(parts)


def block_icon(kind, seed, size=96):
    s = size * 0.5
    body = iso_block(kind, size / 2, size * 0.04, s, seed)
    return svg_open(size, size, f"{kind} block") + body + "</svg>"


# ---------------------------------------------------------------- static art
def stars(rng, w, h, count, twinkle=True):
    out = []
    for k in range(count):
        x, y = rng.randrange(w), rng.randrange(h)
        sz = rng.choice([2, 2, 3, 4])
        col = rng.choice(["#FFFFFF", "#C9D2FF", "#E2CCFF"])
        anim = ""
        if twinkle and k % 3 == 0:
            dur = rng.choice([2.4, 3.1, 3.7, 4.4])
            anim = (f'<animate attributeName="opacity" values="1;.2;1" dur="{dur}s" '
                    f'begin="{rng.random() * 3:.1f}s" repeatCount="indefinite"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" fill="{col}">{anim}</rect>')
    return "".join(out)


def ground_strip(w, y, block=24, rows=3, seed=7, tile_blocks=5):
    """Grass and dirt ground drawn once as a repeating tile to keep the file small."""
    rng = random.Random(seed)
    px = block // 8
    tw, th = block * tile_blocks, block * rows
    cells = []
    for bx in range(tile_blocks):
        for r in range(rows):
            for j in range(8):
                for i in range(8):
                    if r == 0 and (j < 2 or (j == 2 and rng.random() < .5)):
                        col = rng.choice(GRASS)
                    elif r == rows - 1 and rng.random() < .35:
                        col = rng.choice(STONE)
                    else:
                        col = rng.choice(DIRT)
                    cells.append(f'<rect x="{bx * block + i * px}" y="{r * block + j * px}" width="{px}" height="{px}" fill="{col}"/>')
    pid = f"ground{seed}"
    return (f'<defs><pattern id="{pid}" x="0" y="{y}" width="{tw}" height="{th}" patternUnits="userSpaceOnUse">'
            f'{"".join(cells)}</pattern></defs><rect x="0" y="{y}" width="{w}" height="{th}" fill="url(#{pid})"/>')


def floating(block_svg, dy, dur, begin=0):
    return (f'<g>{block_svg}<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 {-dy};0 0" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>')


def banner():
    w, h = 1200, 360
    rng = random.Random(42)
    p = [svg_open(w, h, "Vishweshwaran V, software engineering, ML and generative AI, in a Minecraft-style night scene"),
         f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY_TOP}"/>'
         f'<stop offset=".6" stop-color="{SKY_MID}"/><stop offset="1" stop-color="{SKY_BOT}"/></linearGradient></defs>',
         f'<rect width="{w}" height="{h}" fill="url(#sky)"/>',
         stars(rng, w, 250, 90)]
    # square moon
    p.append('<g transform="translate(1060 24)"><rect width="56" height="56" fill="#E8EDFF"/>'
             '<rect x="8" y="8" width="12" height="12" fill="#C3CBEA"/><rect x="32" y="28" width="16" height="12" fill="#C3CBEA"/>'
             '<rect x="12" y="38" width="8" height="8" fill="#C3CBEA"/></g>')
    # floating blocks
    p.append(floating(iso_block("diamond", 945, 104, 46, 3), 10, 4.2))
    p.append(floating(iso_block("grass", 1055, 140, 42, 9), 12, 5.0, .5))
    p.append(floating(iso_block("amethyst", 1145, 96, 34, 5), 8, 3.6, 1.1))
    # ground
    p.append(ground_strip(w, h - 72))
    # title with a 3D extrusion
    title = "VISHWESHWARAN V"
    tx, ty, sc = 60, 92, 9
    for k in range(4, 0, -1):
        p.append(f'<path d="{text_path(title, tx + k * 2, ty + k * 2, sc)}" fill="{"#1B1240" if k > 2 else "#3B2A7A"}"/>')
    p.append(f'<path d="{text_path(title, tx, ty, sc)}" fill="#EDEBFF"/>')
    p.append(mc_text("SOFTWARE ENGINEER | ML | GENERATIVE AI", 62, 186, 4, fill="#A5B4FC", shadow="#1B1240"))
    p.append(mc_text("CSE @ REC CHENNAI - CLASS OF 2029", 62, 222, 3, fill="#C9C3E8", shadow="#1B1240"))
    # yellow splash text, pulsing like the title screen
    splash = "OPEN TO INTERNSHIPS!"
    sw = text_width(splash, 3)
    p.append(f'<g transform="translate(830 252) rotate(-12)"><g>'
             f'{mc_text(splash, -sw / 2, -10, 3, fill="#FFFF55", shadow="#3F3F15")}'
             f'<animateTransform attributeName="transform" type="scale" values="1;1.08;1" dur="1.1s" repeatCount="indefinite"/>'
             f'</g></g>')
    p.append("</svg>")
    return "".join(p)


def tooltip_box(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{TIP_BG}" fill-opacity=".94"/>'
            f'<rect x="{x + 3}" y="{y + 3}" width="{w - 6}" height="{h - 6}" fill="none" stroke="url(#tipb)" stroke-width="3"/>')


TIP_DEFS = (f'<defs><linearGradient id="tipb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TIP_B1}"/>'
            f'<stop offset="1" stop-color="{TIP_B2}"/></linearGradient></defs>')


def inventory():
    rows = [
        ("LANGUAGES", "#55FFFF", ["PYTHON", "JAVA", "TYPESCRIPT", "JAVASCRIPT", "SQL", "C"]),
        ("ML & DATA", "#FF55FF", ["LIGHTGBM", "SCIKIT-LEARN", "PANDAS", "NUMPY", "SHAP", "OPTUNA", "MLFLOW"]),
        ("BACKEND", "#5555FF", ["FASTAPI", "SPRING BOOT", "SQLALCHEMY", "JDBC", "FLYWAY", "REST"]),
        ("FRONTEND", "#55FF55", ["NEXT.JS", "REACT", "TAILWIND", "STREAMLIT", "HTML/CSS"]),
        ("DATA & OPS", "#FFAA00", ["MYSQL", "POSTGRES", "FIREBASE", "DOCKER", "GH ACTIONS", "VERCEL"]),
    ]
    w, rh, top = 1200, 64, 74
    h = top + rh * len(rows) + 18
    p = [svg_open(w, h, "Tech stack: Python, Java, TypeScript, JavaScript, SQL, C; LightGBM, scikit-learn, pandas, NumPy, SHAP, Optuna, MLflow; FastAPI, Spring Boot, SQLAlchemy, JDBC, Flyway; Next.js, React, Tailwind, Streamlit; MySQL, PostgreSQL, Firebase, Docker, GitHub Actions, Vercel"),
         TIP_DEFS,
         f'<rect width="{w}" height="{h}" fill="#C6C6C6"/>',
         f'<rect x="0" y="0" width="{w}" height="4" fill="#FFFFFF"/><rect x="0" y="0" width="4" height="{h}" fill="#FFFFFF"/>',
         f'<rect x="0" y="{h - 4}" width="{w}" height="4" fill="#555555"/><rect x="{w - 4}" y="0" width="4" height="{h}" fill="#555555"/>',
         mc_text("INVENTORY", 28, 24, 4, fill="#3F3F3F", shadow=None)]
    for r, (label, col, items) in enumerate(rows):
        y = top + r * rh
        p.append(mc_text(label, 28, y + 20, 3, fill="#3F3F3F", shadow=None))
        x = 230
        for it in items:
            bw = text_width(it, 2) + 36
            # slot: dark top-left edge, light bottom-right edge
            p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="50" fill="#8B8B8B"/>'
                     f'<rect x="{x}" y="{y}" width="{bw}" height="4" fill="#373737"/><rect x="{x}" y="{y}" width="4" height="50" fill="#373737"/>'
                     f'<rect x="{x}" y="{y + 46}" width="{bw}" height="4" fill="#FFFFFF"/><rect x="{x + bw - 4}" y="{y}" width="4" height="50" fill="#FFFFFF"/>'
                     f'<rect x="{x + 10}" y="{y + 20}" width="8" height="8" fill="{col}"/>')
            p.append(mc_text(it, x + 24, y + 18, 2, fill="#FFFFFF", shadow="#3F3F3F"))
            x += bw + 8
        assert x < w, (label, x)
    p.append("</svg>")
    return "".join(p)


def footer():
    w, h = 1200, 96
    p = [svg_open(w, h, "Footer"),
         f'<rect width="{w}" height="{h}" fill="{SKY_BOT}"/>',
         stars(random.Random(3), w, 20, 18, twinkle=False),
         ground_strip(w, 24, seed=21)]
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- dynamic data
def _get(url, token=None, data=None, headers=None):
    h = {"User-Agent": "mc-profile-cards", "Accept": "application/json"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def fetch_leetcode():
    q = {"query": "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}}}",
         "variables": {"u": LC_USER}}
    d = _get("https://leetcode.com/graphql", data=json.dumps(q).encode(),
             headers={"Content-Type": "application/json", "Referer": "https://leetcode.com"})
    nums = {x["difficulty"]: x["count"] for x in d["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]}
    return {"easy": nums.get("Easy", 0), "medium": nums.get("Medium", 0), "hard": nums.get("Hard", 0),
            "total": nums.get("All", 0)}


def fetch_github(token):
    repos, page = [], 1
    while True:
        batch = _get(f"https://api.github.com/users/{GH_USER}/repos?per_page=100&type=owner&page={page}", token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r.get("fork")]
    user = _get(f"https://api.github.com/users/{GH_USER}", token)
    events = _get(f"https://api.github.com/users/{GH_USER}/events/public?per_page=100", token)
    today = dt.datetime.now(IST).date()
    active = set()
    for e in events:
        if e.get("type") in ("PushEvent", "PullRequestEvent", "CreateEvent", "IssuesEvent"):
            day = dt.datetime.fromisoformat(e["created_at"].replace("Z", "+00:00")).astimezone(IST).date()
            if 0 <= (today - day).days < 10:
                active.add(day.isoformat())
    return {"stars": sum(r.get("stargazers_count", 0) for r in own), "repos": len(own),
            "followers": user.get("followers", 0), "active_days": len(active)}


def load_cache():
    f = OUT / "stats.json"
    return json.loads(f.read_text()) if f.exists() else {}


# ---------------------------------------------------------------- dynamic cards
def bar(x, y, w, h, frac, col, segs=18):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1A1A1A"/>']
    fill_w = max(0, min(1, frac)) * (w - 4)
    out.append(f'<rect x="{x + 2}" y="{y + 2}" width="{fill_w:.1f}" height="{h - 4}" fill="{col}"/>')
    out.append(f'<rect x="{x + 2}" y="{y + 2}" width="{fill_w:.1f}" height="{(h - 4) // 3}" fill="#FFFFFF" fill-opacity=".35"/>')
    step = (w - 4) / segs
    for k in range(1, segs):
        out.append(f'<rect x="{x + 2 + k * step:.1f}" y="{y + 2}" width="2" height="{h - 4}" fill="#1A1A1A" fill-opacity=".6"/>')
    return "".join(out)


HEART = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]
STAR = ["0001000", "0011100", "1111111", "0111110", "0110110", "1100011"]


def icon(bitmap, x, y, px, col):
    return "".join(f'<rect x="{x + i * px}" y="{y + j * px}" width="{px}" height="{px}" fill="{col}"/>'
                   for j, row in enumerate(bitmap) for i, c in enumerate(row) if c == "1")


def fmt(v):
    return "--" if v is None else str(v)


def stats_card(s):
    w, h = 590, 330
    lc = s.get("leetcode", {})
    gh = s.get("github", {})
    total = lc.get("total")
    p = [svg_open(w, h, f"Player stats. LeetCode solved: {fmt(total)}. GitHub stars: {fmt(gh.get('stars'))}"), TIP_DEFS,
         tooltip_box(0, 0, w, h),
         mc_text("PLAYER STATS", 24, 22, 4, fill="#FFFF55"),
         mc_text("LEETCODE", 24, 66, 3, fill="#FFAA00")]
    # XP level: one level per 10 problems, bar shows progress to the next level
    lvl = (total or 0) // 10
    p.append(mc_text(str(lvl), w - 60, 60, 4, fill=XP, shadow="#1F3F08", anchor="middle"))
    p.append(mc_text("LVL", w - 60, 92, 2, fill="#AAAAAA", anchor="middle"))
    p.append(bar(24, 92, w - 120, 16, ((total or 0) % 10) / 10, XP))
    p.append(mc_text(f"SOLVED {fmt(total)}", 24, 118, 3))
    rows = [("EASY", lc.get("easy"), "#55FF55", 900), ("MEDIUM", lc.get("medium"), "#FFAA00", 1900), ("HARD", lc.get("hard"), "#FF5555", 850)]
    for k, (name, v, col, cap) in enumerate(rows):
        y = 148 + k * 30
        p.append(mc_text(name, 24, y, 3, fill=col))
        p.append(bar(156, y - 3, 320, 16, (v or 0) / cap * 6, col, segs=12))  # scaled so early progress is visible
        p.append(mc_text(fmt(v), w - 30, y, 3, anchor="end"))
    p.append(f'<rect x="24" y="244" width="{w - 48}" height="3" fill="{TIP_B2}"/>')
    p.append(mc_text("GITHUB", 24, 262, 3, fill="#55FFFF"))
    p.append(icon(STAR, 24, 288, 3, "#FFFF55"))
    p.append(mc_text(f"{fmt(gh.get('stars'))} STARS", 52, 290, 3))
    p.append(mc_text(f"{fmt(gh.get('repos'))} REPOS", 214, 290, 3))
    p.append(mc_text(f"{fmt(gh.get('followers'))} FOLLOWERS", 380, 290, 3))
    p.append("</svg>")
    return "".join(p)


QUESTS = [
    "SOLVE ONE LEETCODE MEDIUM", "SHIP ONE CLEAN COMMIT", "WRITE A TEST BEFORE THE FIX",
    "READ ONE ML PAPER ABSTRACT", "REFACTOR ONE FUNCTION", "REVIEW YESTERDAY'S CODE",
    "LEARN ONE NEW SQL TRICK", "DRAW THE SYSTEM DESIGN FIRST", "PRACTISE ONE GRAPH PROBLEM",
    "IMPROVE ONE README", "TRY ONE DP PROBLEM", "BENCHMARK BEFORE OPTIMISING",
    "ADD ONE EDGE-CASE TEST", "EXPLAIN A BUG IN ONE LINE", "BUILD ONE SMALL THING",
    "PRACTISE TWO POINTERS", "READ THE DOCS, NOT JUST STACK OVERFLOW", "CHECK FOR DATA LEAKAGE",
    "SOLVE ONE TREE PROBLEM", "WRITE A CLEAR COMMIT MESSAGE", "PAIR A MODEL WITH A BASELINE",
    "DELETE DEAD CODE", "PRACTISE BINARY SEARCH", "SKETCH AN API CONTRACT",
    "TRY A HARD PROBLEM FOR 30 MIN", "LOG ONE LESSON LEARNED", "PROFILE ONE SLOW PATH",
    "STUDY ONE DESIGN PATTERN", "PRACTISE SLIDING WINDOW", "MAKE ONE THING FASTER",
    "REST. COME BACK STRONGER",
]


def daily_card(s, today):
    w, h = 590, 330
    doy = today.timetuple().tm_yday
    quest = QUESTS[(doy - 1) % len(QUESTS)]
    gh = s.get("github", {})
    active = gh.get("active_days")
    p = [svg_open(w, h, f"Daily status for {today.isoformat()}: quest {quest}"), TIP_DEFS,
         tooltip_box(0, 0, w, h),
         mc_text("DAILY STATUS", 24, 22, 4, fill="#FFFF55"),
         mc_text(f"DAY {doy:03d} OF {today.year}", w - 24, 26, 3, fill="#AAAAAA", anchor="end"),
         mc_text("TODAY'S QUEST", 24, 66, 3, fill="#FF55FF")]
    # wrap quest at ~28 chars
    words, lines, cur = quest.split(), [], ""
    for wd in words:
        if len(cur) + len(wd) + 1 > 29:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    for k, ln in enumerate(lines[:2]):
        p.append(mc_text(ln, 24, 94 + k * 28, 3))
    p.append(mc_text("NOW BUILDING", 24, 160, 3, fill="#55FFFF"))
    p.append(mc_text(NOW_BUILDING, 24, 184, 3))
    p.append(mc_text("ACTIVITY (LAST 10 DAYS)", 24, 222, 3, fill="#FF5555"))
    for k in range(10):
        full = active is not None and k < active
        p.append(icon(HEART, 24 + k * 34, 248, 4, "#FF1F1F" if full else "#3A1A1A"))
        if full:
            p.append(f'<rect x="{24 + k * 34 + 4}" y="252" width="4" height="4" fill="#FFB3B3"/>')
    p.append(mc_text(f"SYNCED {s.get('synced', '--')}", 24, 298, 2, fill="#8888AA", shadow=None))
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- main
def write(name, svg):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--static", action="store_true")
    ap.add_argument("--dynamic", action="store_true")
    ap.add_argument("--sample", action="store_true", help="offline preview numbers")
    a = ap.parse_args()
    if a.static:
        write("banner.svg", banner())
        write("inventory.svg", inventory())
        write("footer.svg", footer())
        for kind, seed in [("diamond", 3), ("bookshelf", 4), ("emerald", 5), ("grass", 6),
                           ("redstone", 7), ("amethyst", 8), ("crafting", 9), ("tnt", 10), ("lapis", 11), ("gold", 12)]:
            write(f"block-{kind}.svg", block_icon(kind, seed))
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import mc_extras as ex
        for i, (num, label, item) in enumerate(ex.HOTBAR):
            write(f"hotbar-{num}.svg", ex.hotbar_slot(num, label, item, selected=(i == 0)))
        write("chat.svg", ex.chat_box())
        for i, t in enumerate(ex.TOASTS):
            write(f"toast-{i + 1}.svg", ex.toast(*t, i))
        for name in ex.RECIPES:
            write(f"recipe-{name}.svg", ex.recipe(name))
        for i, name in enumerate(ex.BIOMES):
            write(f"biome-{name}.svg", ex.biome_divider(name, seed=i + 1))
        write("footer.svg", ex.mob_footer(ground_strip))
    if a.dynamic:
        cache = load_cache()
        now = dt.datetime.now(IST)
        if a.sample:
            cache["leetcode"] = {"easy": 42, "medium": 31, "hard": 4, "total": 77}
            cache["github"] = {"stars": 12, "repos": 19, "followers": 8, "active_days": 6}
        else:
            try:
                cache["leetcode"] = fetch_leetcode()
            except Exception as e:  # keep last good values
                print("leetcode fetch failed:", e)
            try:
                cache["github"] = fetch_github(os.environ.get("GITHUB_TOKEN"))
            except Exception as e:
                print("github fetch failed:", e)
        cache["synced"] = now.strftime("%d %b %Y %H:%M IST").upper()
        if not a.sample:
            OUT.mkdir(parents=True, exist_ok=True)
            (OUT / "stats.json").write_text(json.dumps(cache, indent=2))
        write("stats.svg", stats_card(cache))
        write("daily.svg", daily_card(cache, now.date()))


if __name__ == "__main__":
    main()
