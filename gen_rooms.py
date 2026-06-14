# -*- coding: utf-8 -*-
"""Génère des illustrations d'intérieurs flat (avant/après) en SVG, style déco chaleureux."""
import os

OUT = "src/assets/rooms"
os.makedirs(OUT, exist_ok=True)

# ---- Palettes ----
AFTER = dict(
    wall="#EBE2D3", wallPanel="#D9C6A9", floor="#C69A62", floorLine="#A87C49",
    sofa="#BF6A42", sofaShade="#A35334", cushionA="#1F5057", cushionB="#869E6F",
    wood="#6A4E39", woodLight="#8B6A4A", plantPot="#AE6843", plantA="#5C7E55", plantB="#88A77F",
    sky="#C9E2E5", frame="#204F55", frameB="#2B2724", rug="#ECDFCB", rugAccent="#BF6A42",
    shade="#F3E9D9", metal="#C49A3C", lightOn="#F8EACE", tile="#E8DAC5",
    counter="#6A4E39", cabinet="#204F55", appliance="#E4D4BF",
    tub="#FFFFFF", water="#C9E2E5", towel="#BF6A42",
)
BEFORE = dict(
    wall="#C6C4BE", wallPanel="#BCBAB3", floor="#A49F95", floorLine="#928D83",
    sofa="#8C8278", sofaShade="#7C7269", cushionA="#9B9views", cushionB="#9A938A",
    wood="#7C766C", woodLight="#8C867C", plantPot="#9A938A", plantA="#9aa094", plantB="#a7ab9f",
    sky="#BCC0BD", frame="#9A938A", frameB="#8C867C", rug="#B7B0A4", rugAccent="#9A938A",
    shade="#B7B0A4", metal="#9A938A", lightOn="#D9D5CC", tile="#BCBAB3",
    counter="#7C766C", cabinet="#8C8278", appliance="#B7B0A4",
    tub="#D9D5CC", water="#BCC0BD", towel="#9A938A",
)
# fix typo placeholder
BEFORE["cushionA"] = "#9A938A"

W, H = 1000, 700

def head(extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" font-family="Inter, sans-serif">{extra}')

def shadow(cx, cy, rx, ry, op=0.10):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="{op}"/>'

def base(p, floor_y=512):
    s = f'<rect width="{W}" height="{H}" fill="{p["wall"]}"/>'
    # subtle wall panel band
    s += f'<rect x="0" y="{floor_y-180}" width="{W}" height="180" fill="{p["wallPanel"]}" opacity="0.5"/>'
    s += f'<rect x="0" y="{floor_y}" width="{W}" height="{H-floor_y}" fill="{p["floor"]}"/>'
    s += f'<rect x="0" y="{floor_y}" width="{W}" height="3" fill="#000" opacity="0.06"/>'
    # floor planks
    for i in range(1, 6):
        x = i * W / 6
        s += f'<line x1="{x}" y1="{floor_y}" x2="{x-40}" y2="{H}" stroke="{p["floorLine"]}" stroke-width="2" opacity="0.5"/>'
    return s

def window(p, x, y, w, h, decay=False):
    s = shadow(x+w/2, y+h+8, w/2, 10, 0.06)
    s += f'<rect x="{x-10}" y="{y-10}" width="{w+20}" height="{h+20}" rx="6" fill="{p["wood"]}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{p["sky"]}"/>'
    # simple landscape
    s += f'<rect x="{x}" y="{y+h*0.62}" width="{w}" height="{h*0.38}" fill="{p["plantA"]}" opacity="0.55"/>'
    s += f'<circle cx="{x+w*0.7}" cy="{y+h*0.55}" r="{w*0.16}" fill="{p["plantB"]}" opacity="0.7"/>'
    if not decay:
        s += f'<circle cx="{x+w*0.22}" cy="{y+h*0.22}" r="{w*0.09}" fill="#F6E7C9" opacity="0.9"/>'
    # mullions
    s += f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{p["wood"]}" stroke-width="6"/>'
    s += f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="{p["wood"]}" stroke-width="6"/>'
    if decay:
        s += f'<line x1="{x+8}" y1="{y+8}" x2="{x+40}" y2="{y+70}" stroke="#000" stroke-width="1.5" opacity="0.25"/>'
    return s

def frame(p, x, y, w, h, empty=False):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{p["frame"]}"/>'
    if empty:
        s += f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" fill="{p["wall"]}"/>'
    else:
        s += f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" fill="#FBF6EE"/>'
        s += f'<rect x="{x+12}" y="{y+h*0.5}" width="{w-24}" height="{h*0.4}" fill="{p["frameB"]}" opacity="0.8"/>'
        s += f'<circle cx="{x+w*0.35}" cy="{y+h*0.32}" r="{w*0.12}" fill="{p["sofa"]}" opacity="0.85"/>'
    return s

def plant(p, cx, base_y, scale=1.0, wilted=False):
    s = shadow(cx, base_y+6, 42*scale, 9, 0.10)
    s += f'<path d="M {cx-26*scale} {base_y} L {cx-20*scale} {base_y-60*scale} L {cx+20*scale} {base_y-60*scale} L {cx+26*scale} {base_y} Z" fill="{p["plantPot"]}"/>'
    yy = base_y-60*scale
    if wilted:
        s += f'<path d="M {cx} {yy} q -30 -10 -36 25" stroke="{p["plantA"]}" stroke-width="6" fill="none"/>'
        s += f'<path d="M {cx} {yy} q 26 -6 30 26" stroke="{p["plantA"]}" stroke-width="6" fill="none"/>'
    else:
        for ang,col in [(-1,p["plantA"]),(0,p["plantB"]),(1,p["plantA"])]:
            s += f'<ellipse cx="{cx+ang*36*scale}" cy="{yy-70*scale}" rx="{22*scale}" ry="{62*scale}" fill="{col}" transform="rotate({ang*22} {cx+ang*36*scale} {yy-40*scale})"/>'
        s += f'<ellipse cx="{cx}" cy="{yy-96*scale}" rx="{22*scale}" ry="{66*scale}" fill="{p["plantB"]}"/>'
    return s

def lamp(p, x, base_y):
    s = shadow(x, base_y+4, 34, 8, 0.10)
    s += f'<rect x="{x-4}" y="{base_y-230}" width="8" height="230" fill="{p["wood"]}"/>'
    s += f'<rect x="{x-30}" y="{base_y}" width="60" height="10" rx="5" fill="{p["wood"]}"/>'
    s += f'<path d="M {x-34} {base_y-230} L {x+34} {base_y-230} L {x+22} {base_y-285} L {x-22} {base_y-285} Z" fill="{p["shade"]}"/>'
    return s

def sofa(p, x, y, w, h):
    s = shadow(x+w/2, y+h+6, w/2+10, 16, 0.12)
    # legs
    for lx in [x+18, x+w-26]:
        s += f'<rect x="{lx}" y="{y+h-6}" width="10" height="22" rx="3" fill="{p["wood"]}"/>'
    # base
    s += f'<rect x="{x}" y="{y+h*0.45}" width="{w}" height="{h*0.55}" rx="14" fill="{p["sofa"]}"/>'
    # backrest
    s += f'<rect x="{x+10}" y="{y}" width="{w-20}" height="{h*0.62}" rx="16" fill="{p["sofaShade"]}"/>'
    # seat cushions
    cw = (w-40)/2
    for i in range(2):
        s += f'<rect x="{x+18+i*(cw+4)}" y="{y+h*0.40}" width="{cw}" height="{h*0.32}" rx="12" fill="{p["sofa"]}" stroke="{p["sofaShade"]}" stroke-width="2"/>'
    # armrests
    s += f'<rect x="{x-6}" y="{y+h*0.30}" width="26" height="{h*0.70}" rx="12" fill="{p["sofaShade"]}"/>'
    s += f'<rect x="{x+w-20}" y="{y+h*0.30}" width="26" height="{h*0.70}" rx="12" fill="{p["sofaShade"]}"/>'
    # throw cushions
    s += f'<rect x="{x+30}" y="{y+h*0.26}" width="56" height="56" rx="10" fill="{p["cushionA"]}" transform="rotate(-8 {x+58} {y+h*0.26+28})"/>'
    s += f'<rect x="{x+w-92}" y="{y+h*0.26}" width="56" height="56" rx="10" fill="{p["cushionB"]}" transform="rotate(7 {x+w-64} {y+h*0.26+28})"/>'
    return s

# ---------- SCENES ----------
def living(p, decay=False):
    s = head() + base(p)
    s += window(p, 660, 150, 250, 240, decay)
    s += frame(p, 120, 150, 110, 140, empty=decay)
    s += frame(p, 250, 175, 90, 110, empty=decay)
    # rug
    if not decay:
        s += f'<ellipse cx="450" cy="600" rx="330" ry="70" fill="{p["rug"]}"/>'
        s += f'<ellipse cx="450" cy="600" rx="300" ry="58" fill="none" stroke="{p["rugAccent"]}" stroke-width="3" opacity="0.5"/>'
    else:
        s += f'<ellipse cx="450" cy="600" rx="300" ry="60" fill="{p["rug"]}" opacity="0.6"/>'
    s += sofa(p, 250, 360, 400, 180)
    # coffee table
    s += shadow(450, 632, 110, 14, 0.10)
    s += f'<rect x="360" y="588" width="180" height="22" rx="8" fill="{p["wood"]}"/>'
    s += f'<rect x="372" y="610" width="10" height="34" fill="{p["woodLight"]}"/><rect x="518" y="610" width="10" height="34" fill="{p["woodLight"]}"/>'
    if not decay:
        s += f'<rect x="392" y="572" width="40" height="16" rx="4" fill="{p["cushionA"]}"/>'  # books
        s += f'<circle cx="495" cy="582" r="10" fill="{p["plantB"]}"/>'
    s += plant(p, 880, 600, 1.05, wilted=decay)
    s += lamp(p, 150, 600)
    return s + "</svg>"

def kitchen(p, decay=False):
    s = head() + base(p, floor_y=520)
    # back wall tiles
    s += f'<rect x="60" y="250" width="600" height="120" fill="{p["tile"]}"/>'
    for gx in range(60, 661, 60):
        s += f'<line x1="{gx}" y1="250" x2="{gx}" y2="370" stroke="#000" stroke-width="1" opacity="0.05"/>'
    s += f'<line x1="60" y1="310" x2="660" y2="310" stroke="#000" stroke-width="1" opacity="0.05"/>'
    s += window(p, 700, 200, 210, 200, decay)
    # upper cabinets
    s += f'<rect x="80" y="150" width="220" height="100" rx="6" fill="{p["cabinet"]}"/>'
    s += f'<rect x="80" y="150" width="220" height="100" rx="6" fill="none" stroke="#000" stroke-width="1" opacity="0.08"/>'
    s += f'<circle cx="190" cy="245" r="4" fill="{p["metal"]}"/>'
    # counter
    s += shadow(380, 540, 320, 16, 0.10)
    s += f'<rect x="70" y="400" width="600" height="26" rx="4" fill="{p["counter"]}"/>'
    s += f'<rect x="70" y="426" width="600" height="100" fill="{p["cabinet"]}"/>'
    for cx in [200, 360, 520]:
        s += f'<rect x="{cx}" y="440" width="120" height="78" rx="6" fill="none" stroke="#000" stroke-width="1" opacity="0.10"/>'
        s += f'<rect x="{cx+50}" y="450" width="20" height="5" rx="2" fill="{p["metal"]}"/>'
    # sink + faucet
    s += f'<rect x="120" y="404" width="90" height="18" rx="4" fill="{p["appliance"]}"/>'
    s += f'<path d="M 250 404 v-40 q 0 -16 -16 -16" stroke="{p["metal"]}" stroke-width="6" fill="none"/>'
    if not decay:
        # decor: pendant lights + plant + fruit bowl
        for lx in [330, 430]:
            s += f'<line x1="{lx}" y1="150" x2="{lx}" y2="200" stroke="{p["wood"]}" stroke-width="3"/>'
            s += f'<path d="M {lx-18} 200 a 18 18 0 0 0 36 0 Z" fill="{p["metal"]}"/>'
        s += plant(p, 600, 400, 0.55)
        s += f'<ellipse cx="430" cy="398" rx="34" ry="10" fill="{p["sofa"]}"/>'
        s += f'<circle cx="418" cy="392" r="9" fill="{p["plantB"]}"/><circle cx="438" cy="392" r="9" fill="{p["metal"]}"/>'
    return s + "</svg>"

def bathroom(p, decay=False):
    s = head() + base(p, floor_y=540)
    # tiled wall
    s += f'<rect x="0" y="0" width="{W}" height="360" fill="{p["tile"]}" opacity="0.7"/>'
    for gx in range(0, W+1, 80):
        s += f'<line x1="{gx}" y1="0" x2="{gx}" y2="360" stroke="#000" stroke-width="1" opacity="0.04"/>'
    for gy in range(80, 361, 80):
        s += f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#000" stroke-width="1" opacity="0.04"/>'
    s += window(p, 720, 120, 200, 180, decay)
    # bathtub
    s += shadow(300, 556, 240, 18, 0.12)
    s += f'<rect x="90" y="420" width="420" height="120" rx="40" fill="{p["tub"]}" stroke="#000" stroke-opacity="0.06"/>'
    s += f'<rect x="110" y="438" width="380" height="60" rx="28" fill="{p["water"]}"/>'
    s += f'<path d="M 110 420 v-40 q 0 -16 16 -16" stroke="{p["metal"]}" stroke-width="6" fill="none"/>'
    # mirror + vanity
    s += f'<rect x="610" y="360" width="300" height="160" rx="6" fill="{p["counter"]}"/>'
    s += f'<rect x="650" y="150" width="170" height="150" rx="8" fill="{p["sky"]}" stroke="{p["wood"]}" stroke-width="8"/>'
    s += f'<rect x="690" y="392" width="90" height="20" rx="6" fill="{p["appliance"]}"/>'
    if not decay:
        s += plant(p, 560, 540, 0.6)
        # towels
        s += f'<rect x="150" y="395" width="70" height="26" rx="6" fill="{p["towel"]}"/>'
        s += f'<rect x="848" y="360" width="14" height="90" rx="6" fill="{p["towel"]}"/>'
        s += f'<circle cx="735" cy="120" r="0" />'
    return s + "</svg>"

scenes = {"salon": living, "cuisine": kitchen, "sdb": bathroom}
for name, fn in scenes.items():
    open(f"{OUT}/{name}-apres.svg", "w").write(fn(AFTER, decay=False))
    open(f"{OUT}/{name}-avant.svg", "w").write(fn(BEFORE, decay=True))
    print("généré:", name)
print("Total SVG:", len(os.listdir(OUT)))
