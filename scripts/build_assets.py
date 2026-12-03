"""Generates the pixel-art SVG assets for the cataaap24 profile README.

Everything is drawn from scratch: a 5x7 bitmap font, hand-made sprites
(cat, hearts, gems, stars, moon) and CSS/SMIL animations that GitHub
renders inside <img> tags.
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- palette
INK = "#140b26"        # outline / darkest
NIGHT0 = "#0d0820"
NIGHT1 = "#1a1038"
NIGHT2 = "#2c1656"
PURPLE = "#8f6ae0"
PURPLE_D = "#6b47b8"
LAVENDER = "#c9b3ff"
LILAC = "#e9ddff"
PINK = "#ff7ac8"
PINK_L = "#ffc4e4"
CYAN = "#62f3ff"
GOLD = "#ffd36b"
GRASS = "#3e8d63"
GRASS_D = "#2a6247"
GRASS_L = "#5fb57d"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"

# ---------------------------------------------------------------- 5x7 font
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["#...#", "#...#", "#...#", "#####", "....#", "....#", "....#"],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    ".": [".....", ".....", ".....", ".....", ".....", ".....", "..#.."],
    ":": [".....", "..#..", ".....", ".....", ".....", "..#..", "....."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "x": [".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}


def text_width(s, px, spacing=1):
    return len(s) * (5 + spacing) * px - spacing * px


def pixel_text(s, x, y, px, fill, spacing=1, extra=""):
    """Renders `s` in the bitmap font as a single <path>."""
    d = []
    cx = x
    for ch in s:
        g = FONT.get(ch) or FONT.get(ch.upper(), FONT[" "])
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "#":
                    d.append(f"M{cx + c * px} {y + r * px}h{px}v{px}h-{px}z")
        cx += (5 + spacing) * px
    return f'<path d="{"".join(d)}" fill="{fill}" {extra}/>'


def shadow_text(s, x, y, px, fill, shadow=INK, extra=""):
    return pixel_text(s, x + px, y + px, px, shadow) + pixel_text(s, x, y, px, fill, extra=extra)


# ---------------------------------------------------------------- sprites
def sprite(rows, legend, x, y, px, extra=""):
    """Draws a sprite as one <path> per colour."""
    paths = {}
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            if v in legend:
                paths.setdefault(v, []).append(f"M{x + c * px} {y + r * px}h{px}v{px}h-{px}z")
    out = [f'<path d="{"".join(d)}" fill="{legend[k]}"/>' for k, d in paths.items()]
    return f'<g {extra}>' + "".join(out) + "</g>"


CAT = [
    "..K........K....",
    ".KPK......KPK...",
    ".KPPKKKKKKPPK...",
    ".KBBBBBBBBBBK...",
    "KBBBBBBBBBBBBK..",
    "KBBWWBBBBWWBBK..",
    "KBBWEBBBBWEBBK..",
    "KBCBBBNNBBBCBK..",
    "KBBBBKBBKBBBBK..",
    ".KBBBBBBBBBBK...",
    "..KDBLLLLBDK....",
    ".KDBLLLLLLBDK.K.",
    ".KBBLLLLLLBBKKBK",
    ".KBBLLLLLLBBBBK.",
    ".KBKBBBBBBKBBK..",
    "..KKKKKKKKKKKK..",
]
CAT_LEGEND = {"K": INK, "B": PURPLE, "D": PURPLE_D, "L": LILAC, "P": PINK_L,
              "W": "#ffffff", "E": INK, "N": PINK, "C": "#ff9fd4"}
# eyes split out so they can blink
CAT_BODY = {k: v for k, v in CAT_LEGEND.items() if k not in "WE"}
CAT_EYES = {"W": "#ffffff", "E": INK}

CAT_SLEEP = [r for r in CAT]
CAT_SLEEP[5] = "KBBBBBBBBBBBBK.."
CAT_SLEEP[6] = "KBKKKBBBBKKKBK.."

SLEEPY = [
    "...........K...K..",
    "..........KPK.KPK.",
    "...KKKKKKKKBBKBBK.",
    "..KBBBBBBBBBBBBBBK",
    ".KBBBBBBBBBBBBBBBK",
    "KBBBBBBBBBBKKBBKKK",
    "KBBBBBBBBBBBBBNBBK",
    "KDBBBBBBBBBBBBBBK.",
    "KLDDDBBBBBBBBBBK..",
    ".KLLLKKKKKKKKKK...",
    "..KKK.............",
]

HEART = [
    ".KK.KK.",
    "KHhKHHK",
    "KHHHHHK",
    "KHHHHHK",
    ".KHHHK.",
    "..KHK..",
    "...K...",
]
HEART_LEGEND = {"K": INK, "H": PINK, "h": "#ffe0f1"}
HEART_EMPTY = {"K": INK, "H": "#3a2560", "h": "#4a3375"}

GEM = [
    "...K...",
    "..KcK..",
    ".KcCCK.",
    "KcCCCDK",
    "KCCCDDK",
    ".KCDDK.",
    "..KDK..",
    "...K...",
]
GEM_LEGEND = {"K": INK, "C": LAVENDER, "c": "#ffffff", "D": PURPLE}

MOON = [
    "..LLLL..",
    ".LLLLLL.",
    "LLLL....",
    "LLL.....",
    "LLL.....",
    "LLLL....",
    ".LLLLLL.",
    "..LLLL..",
]

NOTE = [
    "..KKKK",
    "..KMMK",
    "..K..K",
    "..K..K",
    "KKK.KK",
    "KMK.KM",
    "KK..KK",
]


def stars(seed_pts, w, h):
    out = []
    for i, (x, y, s) in enumerate(seed_pts):
        delay = (i * 0.37) % 3
        out.append(
            f'<g class="tw" style="animation-delay:{delay:.2f}s">'
            f'<rect x="{x}" y="{y - s}" width="{s}" height="{s * 3}" fill="{LILAC}"/>'
            f'<rect x="{x - s}" y="{y}" width="{s * 3}" height="{s}" fill="{LILAC}"/></g>'
        )
    return "".join(out)


def grass_strip(y, w, px=6):
    """Pixel grass with a jagged top edge and tiny flowers."""
    out = [f'<rect x="0" y="{y + px}" width="{w}" height="400" fill="{GRASS}"/>']
    tops = []
    for i in range(0, w, px):
        k = (i // px * 7) % 5
        if k in (0, 3):
            tops.append(f"M{i} {y}h{px}v{px}h-{px}z")
    out.append(f'<path d="{"".join(tops)}" fill="{GRASS}"/>')
    light = "".join(f"M{i} {y + px}h{px}v{px}h-{px}z" for i in range(0, w, px * 3))
    out.append(f'<path d="{light}" fill="{GRASS_L}"/>')
    dark = "".join(f"M{i} {y + px * 4}h{px}v{px}h-{px}z" for i in range(px * 2, w, px * 5))
    out.append(f'<path d="{dark}" fill="{GRASS_D}"/>')
    for i, fx in enumerate(range(40, w, 137)):
        col = [PINK, LAVENDER, GOLD][i % 3]
        out.append(f'<rect x="{fx}" y="{y + px * 2}" width="{px}" height="{px}" fill="{col}"/>')
    return "".join(out)


def mountains(base, w):
    """Stepped pixel mountains in two purple layers."""
    out = []
    for layer, (col, amp, off, step) in enumerate([(NIGHT2, 90, 0, 12), ("#3a1d6e", 55, 60, 12)]):
        d = [f"M0 {base}"]
        for x in range(0, w + step, step):
            # triangular peaks
            period = 260 if layer == 0 else 180
            t = ((x + off) % period) / period
            hgt = amp * (1 - abs(2 * t - 1))
            yy = base - int(hgt // step) * step
            d.append(f"L{x} {yy}L{x + step} {yy}")
        d.append(f"L{w} {base}Z")
        out.append(f'<path d="{"".join(d)}" fill="{col}"/>')
    return "".join(out)


STYLE = f"""<style>
.tw{{animation:tw 3s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:1}}}}
.blink{{animation:blink 4s steps(1) infinite}}
@keyframes blink{{0%,92%{{opacity:1}}93%,97%{{opacity:0}}98%{{opacity:1}}}}
.bob{{animation:bob 1.6s steps(2) infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(3px)}}}}
.start{{animation:start 1.2s steps(1) infinite}}
@keyframes start{{0%{{opacity:1}}50%{{opacity:0}}}}
.float{{animation:float 3s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
.zz{{animation:zz 3s linear infinite;opacity:0}}
@keyframes zz{{0%{{opacity:0;transform:translate(0,0)}}20%{{opacity:1}}100%{{opacity:0;transform:translate(18px,-40px)}}}}
.eq{{transform-box:fill-box;transform-origin:50% 100%;animation:eq .9s ease-in-out infinite alternate}}
@keyframes eq{{0%{{transform:scaleY(.15)}}100%{{transform:scaleY(1)}}}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop 1.8s ease-out infinite}}
@keyframes pop{{0%{{transform:scale(.6);opacity:0}}15%{{transform:scale(1.12);opacity:1}}30%,80%{{transform:scale(1);opacity:1}}100%{{opacity:0}}}}
.tile{{animation:tile 2.4s steps(1) infinite}}
@keyframes tile{{0%{{opacity:.95}}33%{{opacity:.25}}66%{{opacity:.6}}}}
.glow{{animation:glow 2.5s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:.35}}50%{{opacity:.8}}}}
</style>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{STYLE}{body}</svg>')


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content), "bytes")


# ================================================================ HEADER
def header():
    W, H = 900, 320
    b = [f"""<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{NIGHT0}"/><stop offset=".6" stop-color="{NIGHT1}"/><stop offset="1" stop-color="#3b1a6b"/></linearGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<radialGradient id="mg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{LAVENDER}" stop-opacity=".45"/><stop offset="1" stop-color="{LAVENDER}" stop-opacity="0"/></radialGradient>
</defs><g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>"""]
    pts = [(60, 40, 2), (140, 90, 2), (230, 30, 3), (330, 70, 2), (420, 24, 2), (510, 60, 3),
           (600, 36, 2), (690, 84, 2), (770, 30, 2), (860, 66, 3), (100, 150, 2), (480, 130, 2),
           (300, 140, 2), (640, 140, 2), (820, 140, 2), (30, 110, 2), (560, 100, 2), (190, 60, 2)]
    b.append(stars(pts, W, H))
    # moon with glow
    b.append(f'<circle cx="790" cy="62" r="58" fill="url(#mg)" class="glow"/>')
    b.append(sprite(MOON, {"L": LILAC}, 766, 38, 6))
    b.append(mountains(262, W))
    b.append(grass_strip(258, W))
    # HUD: hearts + gem counter
    for i in range(3):
        b.append(sprite(HEART, HEART_LEGEND, 26 + i * 38, 22, 4))
    b.append(sprite(GEM, GEM_LEGEND, 26, 62, 3))
    b.append(pixel_text("x 2026", 54, 67, 2, LILAC))
    # title
    title = "CATALINA PINEDA"
    px = 6
    tw = text_width(title, px)
    tx = (W - tw) // 2
    b.append(pixel_text(title, tx + px, 110 + px, px, PURPLE_D))
    b.append(pixel_text(title, tx, 110, px, LILAC))
    b.append(f'<text x="{W // 2}" y="186" text-anchor="middle" font-family="{MONO}" font-size="17" fill="{LAVENDER}">'
             f'ingeniería de sistemas</text>')
    # press start
    ps = "PRESS START"
    b.append(f'<g class="start">{pixel_text(ps, (W - text_width(ps, 3)) // 2, 214, 3, GOLD)}</g>')
    # cat on the grass, music notes floating
    b.append(f'<g class="bob">{sprite(CAT, CAT_BODY, 92, 162, 6)}'
             f'<g class="blink">{sprite(CAT, CAT_EYES, 92, 162, 6)}</g></g>')
    b.append(f'<g class="float">{sprite(NOTE, {"K": PINK, "M": PINK}, 830, 200, 4)}</g>')
    b.append(f'<g class="float" style="animation-delay:1.2s">{sprite(NOTE, {"K": CYAN, "M": CYAN}, 760, 222, 3)}</g>')
    b.append("</g>")
    write("header.svg", svg(W, H, "".join(b), "Catalina Pineda"))


# ================================================================ SECTION TITLES
SECTIONS = {
    "sec-player.svg": ("PLAYER 1", "heart"),
    "sec-quests.svg": ("MISIONES ACTIVAS", "gem"),
    "sec-inventory.svg": ("INVENTARIO", "gem"),
    "sec-map.svg": ("MAPA DEL REINO", "heart"),
    "sec-minigame.svg": ("MINIJUEGO", "gem"),
    "sec-dance.svg": ("MODO BAILE", "note"),
}


def section(name, label, icon):
    W, H = 900, 56
    px = 4
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{NIGHT1}" stroke="{NIGHT2}" stroke-width="2"/>']
    if icon == "heart":
        b.append(sprite(HEART, HEART_LEGEND, 22, 14, 4))
    elif icon == "gem":
        b.append(sprite(GEM, GEM_LEGEND, 22, 12, 4))
    else:
        b.append(sprite(NOTE, {"K": PINK, "M": PINK}, 22, 14, 4))
    b.append(shadow_text(label, 64, 14, px, LILAC))
    # trailing dotted line like an RPG menu
    start = 64 + text_width(label, px) + 24
    dots = "".join(f"M{x} 26h4v4h-4z" for x in range(start, W - 60, 12))
    b.append(f'<path d="{dots}" fill="#3d2575"/>')
    b.append(f'<g class="start">{pixel_text(">", W - 44, 14, 4, GOLD)}</g>')
    write(name, svg(W, H, "".join(b), label.title()))


# ================================================================ PLAYER CARD
def player():
    W, H = 900, 360
    b = [f"""<defs>
<linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#150d2c"/><stop offset="1" stop-color="#22123f"/></linearGradient>
<linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="bar2" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<radialGradient id="halo" cx=".5" cy=".55" r=".55"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".55"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
</defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="url(#card)" stroke="{NIGHT2}" stroke-width="2"/>
<path d="M1 44h{W - 2}" stroke="{NIGHT2}" stroke-width="2"/>
<circle cx="28" cy="23" r="7" fill="#ff5f7e"/><circle cx="50" cy="23" r="7" fill="{GOLD}"/><circle cx="72" cy="23" r="7" fill="#5fe3a1"/>
<text x="{W // 2}" y="28" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{LAVENDER}" opacity=".8">player_1.sav</text>"""]
    # avatar frame
    b.append(f'<rect x="34" y="70" width="230" height="230" rx="14" fill="{NIGHT0}" stroke="{PURPLE_D}" stroke-width="3"/>')
    b.append(f'<rect x="34" y="70" width="230" height="230" rx="14" fill="url(#halo)" class="glow"/>')
    # floor line in frame
    b.append(f'<rect x="54" y="262" width="190" height="6" fill="{NIGHT2}"/>')
    b.append(f'<g class="bob">{sprite(CAT, CAT_BODY, 69, 102, 10)}<g class="blink">{sprite(CAT, CAT_EYES, 69, 102, 10)}</g></g>')
    b.append(pixel_text("LV 99", 52, 312, 3, GOLD))
    for i in range(3):
        b.append(sprite(HEART, HEART_LEGEND, 168 + i * 30, 309, 3))
    # name & handle
    x0 = 300
    b.append(shadow_text("CATALINA PINEDA", x0, 70, 4, LILAC))
    b.append(f'<text x="{x0}" y="122" font-family="{MONO}" font-size="16" fill="{PINK}">@cataaap24</text>')
    rows = [
        ("CLASE", "Estudiante de Ingeniería de Sistemas"),
        ("BASE", "Villavicencio, Colombia"),
        ("BUFFS", "lógica, arquitectura limpia, matemáticas"),
        ("SIDE QUESTS", "cocinar, música, Just Dance"),
    ]
    y = 156
    for k, v in rows:
        b.append(f'<text x="{x0}" y="{y}" font-family="{MONO}" font-size="14" fill="{LAVENDER}" opacity=".7">{k}</text>')
        b.append(f'<text x="{x0 + 120}" y="{y}" font-family="{MONO}" font-size="15" fill="{LILAC}">{v}</text>')
        y += 28
    # stat bars
    stats = [("LOGICA", .86, "bar"), ("CODIGO", .78, "bar"), ("RITMO", .95, "bar2"), ("AMOR GATUNO", 1.0, "bar2")]
    y = 268
    col_w = 270
    for i, (k, v, g) in enumerate(stats):
        cx = x0 + (i % 2) * (col_w + 30)
        cy = y + (i // 2) * 36
        b.append(pixel_text(k, cx, cy, 2, LAVENDER))
        b.append(f'<rect x="{cx}" y="{cy + 18}" width="{col_w}" height="10" rx="2" fill="{NIGHT0}" stroke="{NIGHT2}"/>')
        full = int((col_w - 4) * v)
        b.append(f'<rect x="{cx + 2}" y="{cy + 20}" width="0" height="6" fill="url(#{g})">'
                 f'<animate attributeName="width" from="0" to="{full}" dur="1.6s" begin="{.2 + i * .25:.2f}s" fill="freeze"/></rect>')
        label = "MAX" if v >= 1 else f"{int(v * 100)}"
        b.append(pixel_text(label, cx + col_w - text_width(label, 2), cy, 2, GOLD if v >= 1 else PINK_L))
    write("player.svg", svg(W, H, "".join(b), "Player 1: Catalina Pineda"))


# ================================================================ DANCE FLOOR
def dance():
    W, H = 900, 150
    b = [f"""<defs><linearGradient id="eqg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset=".6" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="{NIGHT0}" stroke="{NIGHT2}" stroke-width="2"/>"""]
    # disco floor tiles
    cols = [PURPLE, PINK, CYAN, GOLD, LAVENDER]
    tw_, th = 36, 14
    for r in range(2):
        for c in range(W // tw_):
            x = c * tw_ + (r * tw_ // 2) - 10
            if x < 6 or x + tw_ > W - 6:
                continue
            col = cols[(c + r * 2) % len(cols)]
            delay = ((c * 3 + r * 5) % 8) * .3
            b.append(f'<rect class="tile" style="animation-delay:{delay:.1f}s" x="{x + 2}" y="{H - 40 + r * (th + 3)}" '
                     f'width="{tw_ - 4}" height="{th}" rx="2" fill="{col}" opacity=".6"/>')
    # dancing cat + combo on the left
    b.append(f'<g class="bob" style="animation-duration:.5s">{sprite(CAT, CAT_BODY, 30, 18, 4)}<g class="blink">{sprite(CAT, CAT_EYES, 30, 18, 4)}</g></g>')
    b.append(pixel_text("COMBO", 104, 30, 3, LAVENDER))
    b.append(pixel_text("x 128", 104, 58, 3, LILAC))
    # equalizer in the middle
    n = 24
    bw = 10
    gap = 6
    start = 250
    for i in range(n):
        h = 26 + ((i * 37) % 46)
        dur = .5 + ((i * 13) % 7) / 10
        b.append(f'<rect class="eq" style="animation-duration:{dur:.2f}s;animation-delay:{(i % 5) * .11:.2f}s" '
                 f'x="{start + i * (bw + gap)}" y="{H - 48 - h}" width="{bw}" height="{h}" fill="url(#eqg)" rx="1"/>')
    # PERFECT on the right
    perf = "PERFECT!"
    pw = text_width(perf, 4)
    px0 = W - pw - 30
    b.append(f'<g class="pop">{pixel_text(perf, px0 + 4, 40 + 4, 4, PURPLE_D)}{pixel_text(perf, px0, 40, 4, GOLD)}</g>')
    for i, (sx_, sy_) in enumerate([(px0 - 18, 30), (px0 + pw + 4, 26), (px0 + pw // 2, 82)]):
        b.append(f'<g class="tw" style="animation-delay:{i * .5}s"><rect x="{sx_}" y="{sy_ - 3}" width="3" height="9" fill="{CYAN}"/><rect x="{sx_ - 3}" y="{sy_}" width="9" height="3" fill="{CYAN}"/></g>')
    write("dance.svg", svg(W, H, "".join(b), "Dance mode"))


# ================================================================ FOOTER
def footer():
    W, H = 900, 200
    b = [f"""<defs><linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NIGHT0}"/><stop offset="1" stop-color="#3b1a6b"/></linearGradient>
<clipPath id="r2"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#r2)"><rect width="{W}" height="{H}" fill="url(#sky2)"/>"""]
    b.append(stars([(80, 30, 2), (200, 60, 2), (330, 26, 3), (470, 50, 2), (600, 22, 2), (720, 54, 2), (850, 34, 3), (540, 90, 2), (140, 100, 2)], W, H))
    b.append(mountains(150, W))
    b.append(grass_strip(146, W))
    sx, sy, spx = 110, 66, 5
    b.append(f'<g class="bob" style="animation-duration:3s">{sprite(CAT_SLEEP, CAT_LEGEND, sx, sy, spx)}</g>')
    for i, (dx, s) in enumerate([(0, 2), (14, 3), (30, 4)]):
        b.append(f'<g class="zz" style="animation-delay:{i}s">{pixel_text("Z", sx + 72 + dx, sy - 4 - i * 6, s, LAVENDER)}</g>')
    msg = "GRACIAS POR VISITAR"
    b.append(shadow_text(msg, (W - text_width(msg, 4)) // 2 + 60, 64, 4, LILAC))
    sv = "GUARDANDO PARTIDA"
    svx = (W - text_width(sv, 2)) // 2 + 60
    b.append(pixel_text(sv, svx, 112, 2, LAVENDER))
    for i in range(3):
        b.append(f'<rect class="start" style="animation-delay:{i * .3:.1f}s" x="{svx + text_width(sv, 2) + 8 + i * 8}" y="124" width="4" height="4" fill="{GOLD}"/>')
    for i in range(3):
        b.append(sprite(HEART, HEART_LEGEND, W - 140 + i * 32, 104, 3))
    b.append("</g>")
    write("footer.svg", svg(W, H, "".join(b), "Gracias por visitar"))


header()
for n, (lab, ic) in SECTIONS.items():
    section(n, lab, ic)
player()
dance()
footer()
