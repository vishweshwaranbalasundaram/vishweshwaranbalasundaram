"""Extra pixel-art pieces for the profile README: hotbar, chat intro, achievement
toasts, crafting recipes, biome dividers and original pixel mobs.

Run through mc_cards.py --static. Everything is original pixel art drawn with
SVG rectangles.
"""
from __future__ import annotations

import random

from mc_cards import (DIRT, GRASS, STONE, SHADOW, TIP_DEFS, iso_block, mc_text,
                      svg_open, text_width, tooltip_box)

# ---------------------------------------------------------------- item sprites
PAL = {
    "k": "#1B1B1B", "C": "#A8FFF4", "c": "#33D6C6", "w": "#8B5A2B", "W": "#5E3A17",
    "y": "#F6D13A", "Y": "#B8901A", "r": "#E23B2E", "g": "#35E27A", "G": "#138A45",
    "p": "#EFE6CF", "b": "#3F6FE0", "P": "#7D3FC4", "L": "#B98AF0", "s": "#9A9A9A",
    "S": "#5C5C5C", "o": "#F08A24", "e": "#111111", "v": "#FFFFFF", "n": "#8F2E2E",
}

SPRITES = {
    "sword": [
        "...kk...", "..kCck..", "..kCck..", "..kCck..", "..kCck..", "..kCck..",
        "..kCck..", "..kCck..", "..kCck..", "kkkyykkk", "kyyyyyyk", "kkkwwkkk",
        "..kwwk..", "..kwWk..", "..kyyk..", "...kk...",
    ],
    "pickaxe": [
        ".kkkkkkkkkk.", "kCCccccccCCk", "kckkkwwkkkck", "kk..kwWk..kk",
        "....kwwk....", "....kWwk....", "....kwwk....", "....kwWk....",
        "....kwwk....", "....kWwk....", "....kwwk....", "....kkkk....",
    ],
    "book": [
        ".kkkkkkkkk", "kPPPPPPPpk", "kPyyyyyPpk", "kPPPPPPPpk", "kPPyyyPPpk",
        "kPPPPPPPpk", "kPPPPPPPpk", "kPLPPPPPpk", "kPPPPPPPpk", "kPPPPPPPpk",
        "kkkkkkkkpk", ".kpppppppk", "..kkkkkkkk",
    ],
    "compass": [
        "...kkkk...", ".kksssskk.", ".ksppppsk.", "kspppprpsk", "ksppprppsk",
        "ksppbpppsk", "kspbppppsk", ".ksppppsk.", ".kksssskk.", "...kkkk...",
    ],
    "chest": [
        "kkkkkkkkkkkk", "kwwwwwwwwwwk", "kwWwwwwwwWwk", "kwwwwwwwwwwk",
        "kkkkkyykkkkk", "kwwwwyywwwwk", "kwWwwwwwwWwk", "kwwwwwwwwwwk",
        "kwwwwwwwwwwk", "kkkkkkkkkkkk",
    ],
    "potion": [
        "...kkkk...", "...kwwk...", "...kppk...", "...kppk...", "..kpPPpk..",
        ".kpPPPPPk.", "kpPPLPPPPk", "kPPPPPPLPk", "kPPLPPPPPk", "kPPPPPPPPk",
        ".kPPPPPPk.", "..kkkkkk..",
    ],
    "gem": [
        "...kkkk...", "..kgGGgk..", ".kgGggGgk.", "kgGggggGgk", "kGggGGggGk",
        "kGggGGggGk", "kgGggggGgk", ".kgGggGgk.", "..kgGGgk..", "...kkkk...",
    ],
    "map": [
        "kkkkkkkkkk", "kppppppppk", "kpggpbbppk", "kpgggbbbpk", "kppgprrbpk",
        "kpbbprrppk", "kpbbppggpk", "kppppgggpk", "kppppppppk", "kkkkkkkkkk",
    ],
    "star": [
        "....kk....", "...kyyk...", "...kyyk...", "kkkkyykkkk", "kyyyyyyyyk",
        ".kyyyyyyk.", "..kyyyyk..", ".kyykkyyk.", ".kyk..kyk.", ".kk....kk.",
    ],
    "bug": [
        ".k......k.", "..k....k..", "..GGGGGG..", ".GveGGveG.", "GGGGGGGGGG",
        "GgGgGgGgGG", ".GGGGGGGG.", ".k.k..k.k.",
    ],
    "duck": [
        "...yyy....", "..yyyyy...", "..yeyyyoo.", "..yyyyyoo.", "...yyy....",
        ".yyyyyyy..", "yyyyyyyyy.", "yyYyyyyyy.", ".yyyyyyy..",
    ],
}


def sprite(name, x, y, px, rotate=None):
    rows = SPRITES[name]
    h, w = len(rows), max(len(r) for r in rows)
    rects = "".join(
        f'<rect x="{i * px}" y="{j * px}" width="{px}" height="{px}" fill="{PAL[c]}"/>'
        for j, row in enumerate(rows) for i, c in enumerate(row) if c in PAL
    )
    tr = f"translate({x} {y})"
    if rotate:
        tr += f" rotate({rotate} {w * px / 2} {h * px / 2})"
    return f'<g transform="{tr}">{rects}</g>', w * px, h * px


def sprite_centered(name, cx, cy, px, rotate=None):
    rows = SPRITES[name]
    h, w = len(rows), max(len(r) for r in rows)
    return sprite(name, cx - w * px / 2, cy - h * px / 2, px, rotate)[0]


# ---------------------------------------------------------------- hotbar navigation
HOTBAR = [
    ("1", "ABOUT", "compass"), ("2", "STATS", "potion"), ("3", "BUILDS", "pickaxe"),
    ("4", "ACHIEVE", "gem"), ("5", "QUESTS", "map"), ("6", "STACK", "chest"),
    ("7", "WORLD", "grass"), ("8", "LINKEDIN", "book"), ("9", "LEETCODE", "sword"),
]


def hotbar_slot(num, label, item, selected=False):
    w, h = 112, 112
    p = [svg_open(w, h, f"Hotbar slot {num}: {label.lower()}")]
    p.append('<g transform="translate(8 0)">'
             '<rect x="4" y="4" width="88" height="88" fill="#4A4A4A"/>'
             '<rect x="8" y="8" width="80" height="80" fill="#8B8B8B"/>'
             '<rect x="8" y="8" width="80" height="4" fill="#373737"/><rect x="8" y="8" width="4" height="80" fill="#373737"/>'
             '<rect x="8" y="84" width="80" height="4" fill="#C6C6C6"/><rect x="84" y="8" width="4" height="80" fill="#C6C6C6"/>')
    if item == "grass":
        p.append(iso_block("grass", 48, 20, 28, 6))
    else:
        rot = -45 if item in ("sword", "pickaxe") else None
        rows = SPRITES[item]
        px = 4 if max(len(rows), max(len(r) for r in rows)) <= 12 else 3
        p.append(sprite_centered(item, 48, 48, px, rot))
    p.append(mc_text(num, 80, 70, 2, anchor="end"))
    if selected:
        p.append('<rect x="2" y="2" width="92" height="92" fill="none" stroke="#FFFFFF" stroke-width="4">'
                 '<animate attributeName="stroke-opacity" values="1;.55;1" dur="1.6s" repeatCount="indefinite"/></rect>')
    p.append("</g>")
    p.append(mc_text(label, 56, 98, 2, fill="#E8E8FF", shadow="#1B1240", anchor="middle"))
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- chat intro
CHAT = [
    ("VISHWESHWARAN JOINED THE GAME", "#FFFF55"),
    ("<VISHWESHWARAN> HEY! I BUILD ML SYSTEMS AND BACKENDS.", "#FFFFFF"),
    ("[SERVER] ATTEND-IQ V2 RELEASED: SPRING BOOT + NEXT.JS", "#AAAAAA"),
    ("[SERVER] AEGISKEV IS FORECASTING CVE EXPLOITATION", "#AAAAAA"),
    ("<VISHWESHWARAN> NOW CRAFTING FRESHCAST ON AN ESP32-CAM", "#FFFFFF"),
    ("<VISHWESHWARAN> OPEN TO SWE AND ML INTERNSHIPS. SAY HI!", "#55FF55"),
]


def chat_box():
    w, lh, top = 1200, 30, 22
    h = top + lh * len(CHAT) + 64
    p = [svg_open(w, h, "Game chat: Vishweshwaran joined the game. He builds ML systems and backends, "
                        "is building FreshCast on an ESP32-CAM, and is open to SWE and ML internships.")]
    p.append(f'<rect width="{w}" height="{h}" rx="6" fill="#000000" fill-opacity=".55"/>')
    for k, (line, col) in enumerate(CHAT):
        y = top + k * lh
        p.append(f'<g opacity="0">{mc_text(line, 24, y, 3, fill=col)}'
                 f'<animate attributeName="opacity" from="0" to="1" begin="{0.3 + k * 0.7:.1f}s" dur=".2s" fill="freeze"/></g>')
    iy = top + lh * len(CHAT) + 14
    p.append(f'<rect x="16" y="{iy}" width="{w - 32}" height="34" fill="#000000" fill-opacity=".6"/>')
    p.append(mc_text("> /HIRE VISHWESHWARAN", 28, iy + 10, 3, fill="#DDDDDD"))
    cx = 28 + text_width("> /HIRE VISHWESHWARAN", 3) + 8
    p.append(f'<rect x="{cx}" y="{iy + 26}" width="14" height="3" fill="#DDDDDD">'
             f'<animate attributeName="opacity" values="1;1;0;0" dur="1s" repeatCount="indefinite"/></rect>')
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- achievement toasts
TOASTS = [
    ("star", "HACKTRAIL WENT LIVE", "HACKATHON FINDER ON VERCEL"),
    ("gem", "ATTEND-IQ V2 RELEASED", "FULL-STACK ATTENDANCE PORTAL"),
    ("potion", "LEAKAGE-PROOF MODEL", "AEGISKEV: 7 GUARDRAILS, TESTED"),
    ("pickaxe", "HACKATHON BUILD", "PAYTRIX FOR A RAZORPAY HACKATHON"),
    ("book", "INTERNSHIP QUEST", "QSKILL AI/ML, DEC 2026 - JAN 2027"),
    ("compass", "TEAM PLAYER", "TECH ASSOCIATE AT DEVS REC"),
]


def toast(icon_name, title, sub, idx):
    w, h = 580, 96
    rot = -45 if icon_name in ("sword", "pickaxe") else None
    body = ('<rect width="580" height="96" fill="#212121"/>'
            '<rect x="4" y="4" width="572" height="88" fill="#2B2B2B" stroke="#5C5C5C" stroke-width="4"/>'
            '<rect x="16" y="16" width="64" height="64" fill="#3A3A3A"/>'
            + sprite_centered(icon_name, 48, 48, 4, rot)
            + mc_text("ACHIEVEMENT UNLOCKED!", 100, 18, 3, fill="#FFFF55")
            + mc_text(title, 100, 44, 3, fill="#FFFFFF")
            + mc_text(sub, 100, 72, 2, fill="#AAAAAA", shadow=None))
    # slides in from the right like a game toast, then stays
    return (svg_open(w, h, f"Achievement unlocked: {title.lower()}. {sub.lower()}")
            + f'<g transform="translate(600 0)">{body}'
            f'<animateTransform attributeName="transform" type="translate" values="600 0;0 0" dur=".5s" '
            f'begin="{0.2 + idx * 0.35:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/></g></svg>')


# ---------------------------------------------------------------- crafting recipes
RECIPES = {
    "aegiskev": (["PYTHON", "LIGHTGBM", "FASTAPI"], "diamond"),
    "attendiq": (["JAVA", "SPRING", "MYSQL"], "bookshelf"),
    "paytrix": (["FASTAPI", "POLICIES", "LEDGER"], "emerald"),
    "hacktrail": (["HTML", "CSS", "JS"], "grass"),
}


def recipe(name):
    ings, result = RECIPES[name]
    w, h = 600, 120
    p = [svg_open(w, h, f"Crafting recipe: {' + '.join(i.lower() for i in ings)}"),
         '<rect width="600" height="120" fill="#C6C6C6"/>',
         '<rect width="600" height="4" fill="#FFFFFF"/><rect width="4" height="120" fill="#FFFFFF"/>',
         '<rect y="116" width="600" height="4" fill="#555555"/><rect x="596" width="4" height="120" fill="#555555"/>']
    x = 20
    for k, ing in enumerate(ings):
        bw = 122
        p.append(f'<rect x="{x}" y="24" width="{bw}" height="72" fill="#8B8B8B"/>'
                 f'<rect x="{x}" y="24" width="{bw}" height="4" fill="#373737"/><rect x="{x}" y="24" width="4" height="72" fill="#373737"/>'
                 f'<rect x="{x}" y="92" width="{bw}" height="4" fill="#FFFFFF"/><rect x="{x + bw - 4}" y="24" width="4" height="72" fill="#FFFFFF"/>')
        p.append(mc_text(ing, x + bw / 2, 53, 2, fill="#FFFFFF", anchor="middle"))
        x += bw + 10
    # arrow
    p.append('<g fill="#8B8B8B"><rect x="424" y="54" width="40" height="12"/>'
             '<rect x="464" y="46" width="8" height="28"/><rect x="472" y="50" width="8" height="20"/><rect x="480" y="56" width="8" height="8"/></g>')
    p.append('<rect x="498" y="16" width="88" height="88" fill="#8B8B8B"/>'
             '<rect x="498" y="16" width="88" height="4" fill="#373737"/><rect x="498" y="16" width="4" height="88" fill="#373737"/>'
             '<rect x="498" y="100" width="88" height="4" fill="#FFFFFF"/><rect x="582" y="16" width="4" height="88" fill="#FFFFFF"/>')
    p.append(iso_block(result, 542, 28, 32, 3))
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- biome dividers
BIOMES = {
    "plains": (GRASS, DIRT, "#2E6B1C"),
    "desert": (["#E3D59B", "#D8C785", "#EEE2AE", "#CDBB78"], ["#C9B36A", "#B9A35C", "#D6C27A", "#A8934E"], "#8A7A3A"),
    "snow": (["#F4F8FF", "#E6EEFA", "#FFFFFF", "#DCE6F4"], ["#9FC4F0", "#86B2E8", "#B6D3F5", "#7AA5DD"], "#4F7BB8"),
    "nether": (["#7A2424", "#6A1C1C", "#8E2E2E", "#5E1818"], ["#7A2424", "#6A1C1C", "#8E2E2E", "#5E1818"], "#2A0A0A"),
    "end": (["#E9EDB0", "#DDE29E", "#F2F5C2", "#D2D88F"], ["#DDE29E", "#C9CF86", "#E9EDB0", "#BFC57C"], "#3A2A58"),
}


def biome_divider(name, seed=1):
    top, base, _ = BIOMES[name]
    rng = random.Random(seed)
    w, h, px = 1200, 48, 6
    cols = 20  # tile width in pixels
    cells = []
    for j in range(h // px):
        for i in range(cols):
            pal = top if j < 2 else base
            cells.append(f'<rect x="{i * px}" y="{j * px}" width="{px}" height="{px}" fill="{rng.choice(pal)}"/>')
    tw = cols * px
    out = [svg_open(w, h, f"{name} divider"),
           f'<defs><pattern id="t{name}" width="{tw}" height="{h}" patternUnits="userSpaceOnUse">{"".join(cells)}</pattern></defs>',
           f'<rect width="{w}" height="{h}" fill="url(#t{name})"/>']
    # biome details
    if name == "plains":
        for x in range(30, w, 140):
            c = rng.choice(["#FF5555", "#FFFF55", "#55AAFF"])
            out.append(f'<rect x="{x}" y="0" width="6" height="6" fill="{c}"/><rect x="{x}" y="6" width="6" height="6" fill="#2E6B1C"/>')
    elif name == "desert":
        for x in range(80, w, 260):
            out.append(f'<rect x="{x}" y="0" width="12" height="12" fill="#2F7D32"/><rect x="{x + 2}" y="2" width="2" height="2" fill="#1B4D1E"/>')
    elif name == "snow":
        for x in range(50, w, 110):
            out.append(f'<rect x="{x}" y="14" width="18" height="6" fill="#DFF1FF" fill-opacity=".8"/>')
    elif name == "nether":
        for x in range(0, w, 220):
            out.append(f'<rect x="{x + 40}" y="12" width="60" height="18" fill="#FF7A00">'
                       f'<animate attributeName="fill" values="#FF7A00;#FFB000;#FF5A00;#FF7A00" dur="2.4s" repeatCount="indefinite"/></rect>'
                       f'<rect x="{x + 52}" y="18" width="12" height="6" fill="#FFE066"/>')
    elif name == "end":
        for x in range(60, w, 180):
            out.append(f'<rect x="{x}" y="6" width="6" height="6" fill="#C46BFF"><animate attributeName="opacity" '
                       f'values="1;.2;1" dur="{rng.choice([1.8, 2.4, 3.0])}s" repeatCount="indefinite"/></rect>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- footer with mobs
def mob_footer(ground):
    w, h = 1200, 190
    p = [svg_open(w, h, "Footer: a pixel bug walks across the ground while a rubber duck debugger watches. Thanks for visiting."),
         '<rect width="1200" height="190" fill="#1B1240"/>']
    rng = random.Random(8)
    for _ in range(26):
        x, y = rng.randrange(w), rng.randrange(80)
        p.append(f'<rect x="{x}" y="{y}" width="3" height="3" fill="#C9D2FF"/>')
    p.append(mc_text("THANKS FOR VISITING MY WORLD", 600, 30, 4, fill="#FFFF55", shadow="#3F3F15", anchor="middle"))
    p.append(mc_text("COME BACK TOMORROW FOR A NEW DAILY QUEST", 600, 70, 2, fill="#C9C3E8", anchor="middle"))
    gy = 118
    p.append(ground(w, gy))
    # rubber duck debugger
    duck, dw, dh = sprite("duck", 960, gy - 36, 4)
    p.append(duck)
    p.append(mc_text("RUBBER DUCK", 978, gy - 62, 2, fill="#FFFFFF", anchor="middle"))
    # a bug walking across
    bug = sprite("bug", 0, gy - 32, 4)[0]
    p.append(f'<g>{bug}<animateTransform attributeName="transform" type="translate" values="-60 0;1260 0" '
             f'dur="14s" repeatCount="indefinite"/>'
             f'<animateTransform attributeName="transform" type="translate" additive="sum" values="0 0;0 -4;0 0" '
             f'dur=".4s" repeatCount="indefinite"/></g>')
    p.append("</svg>")
    return "".join(p)
