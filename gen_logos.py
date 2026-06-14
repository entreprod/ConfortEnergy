from PIL import Image, ImageDraw, ImageFont
import math

S = 3
FD = "/usr/share/fonts/truetype/dejavu/"
def f(n, sz): return ImageFont.truetype(FD+n, sz*S)
F_H    = f("DejaVuSans-Bold.ttf", 22)
F_LG   = f("DejaVuSans-Bold.ttf", 15)
F_SM   = f("DejaVuSans.ttf", 8)
F_CAP  = f("DejaVuSans-Bold.ttf", 10)
F_LAB  = f("DejaVuSans.ttf", 10)
F_ROW  = f("DejaVuSans-Bold.ttf", 11)

# Palettes: (name, bg, col_main, col_accent, txt_main, txt_sub)
PALS = [
    ("Marine & Pétrole",  (13, 27, 42),    (44,107,107),  (100,180,170), (255,255,255), (150,200,200)),
    ("Pétrole & Orange",  (255,255,255),   (35,90,90),    (224,112,32),  (25, 40, 55),  (100,125,140)),
    ("Vert & Ardoise",    (246,249,246),   (26, 74, 58),  (74, 85,104),  (22, 36, 28),  ( 80,100, 90)),
]

STYLES = [
    "1 · Maison améliorée",
    "2 · Chantier & blueprint",
    "3 · Toit minimaliste",
    "4 · Monogramme C+maison",
]

CW, CH = 300*S, 160*S
GAP = 14*S
ROW_LBL = 22*S
HDR = 70*S

TOTAL_W = 3*CW + 4*GAP
TOTAL_H = HDR + 4*(CH + ROW_LBL + GAP) + GAP

img = Image.new("RGB", (TOTAL_W, TOTAL_H), (238, 241, 244))
d   = ImageDraw.Draw(img)

# ── Header ────────────────────────────────────────────────────────────────
d.text((TOTAL_W//2, 18*S), "PROPOSITIONS LOGO — CONFORT ENERGY",
        font=F_H, fill=(20,37,58), anchor="mm")
d.text((TOTAL_W//2, 44*S),
        "4 styles × 3 palettes · tagline : « Votre confort, notre métier »",
        font=F_LAB, fill=(91,107,122), anchor="mm")

# Palette swatches + labels
for ci, (pname, bg, c1, c2, tm, ts) in enumerate(PALS):
    cx = GAP + ci*(CW+GAP) + CW//2
    cy = 60*S
    for i, col in enumerate([bg, c1, c2]):
        r = 8*S
        ox = cx - 26*S + i*28*S
        d.ellipse([ox, cy-r, ox+2*r, cy+r],
                  fill=col, outline=(180,185,190), width=1*S)
    d.text((cx, cy+14*S), pname, font=F_CAP, fill=(60,75,90), anchor="mm")

# ── Logo drawing ──────────────────────────────────────────────────────────
def logo_cell(d, x, y, w, h, style, pal):
    _, bg, c1, c2, tm, ts = pal
    # card
    d.rounded_rectangle([x,y,x+w,y+h], radius=10*S, fill=bg,
                         outline=(200,207,214), width=1*S)

    # icon area: left ~38% of card
    icon_cx = x + int(w*0.19)
    icon_cy = y + h//2
    icon_r  = int(h*0.36)

    if style == 0:
        # ── Maison remplie épurée ──────────────────────────────────────
        bx = icon_cx - 30*S;  bw2 = 60*S
        by = icon_cy - 4*S;   bh2 = 36*S
        # body
        d.rectangle([bx, by, bx+bw2, by+bh2], fill=c1)
        # roof
        d.polygon([(icon_cx, icon_cy-48*S),
                   (bx-12*S, by+2*S),
                   (bx+bw2+12*S, by+2*S)], fill=c1)
        # chimney
        d.rectangle([bx+bw2-16*S, by-18*S, bx+bw2-6*S, by+3*S], fill=c2)
        # window
        d.rectangle([bx+8*S, by+6*S, bx+20*S, by+18*S], fill=c2)
        # door
        d.rectangle([icon_cx-8*S, by+bh2-20*S,
                     icon_cx+8*S, by+bh2], fill=bg)

    elif style == 1:
        # ── Blueprint / outline + lignes chantier ─────────────────────
        # fond damier subtil
        sq = 12*S
        for ri in range(10):
            for ci2 in range(8):
                rx = x+4*S + ci2*sq
                ry2 = y+4*S + ri*sq
                if rx < x+w-4*S and ry2 < y+h-4*S:
                    if (ri+ci2)%2==0:
                        col_bg_lite = tuple(min(255,v+8) for v in bg)
                        d.rectangle([rx, ry2, min(rx+sq, x+w-4*S),
                                     min(ry2+sq, y+h-4*S)], fill=col_bg_lite)
        bx = icon_cx-28*S; bw2 = 56*S
        by = icon_cy-4*S;  bh2 = 34*S
        lw = 3*S
        d.rectangle([bx,by,bx+bw2,by+bh2], outline=c1, width=lw)
        d.polygon([(icon_cx, icon_cy-46*S),
                   (bx-10*S, by+2*S),
                   (bx+bw2+10*S, by+2*S)], outline=c1, width=lw)
        # croix de chantier
        ccx, ccy = icon_cx+38*S, icon_cy-38*S
        d.line([(ccx-8*S, ccy),(ccx+8*S, ccy)], fill=c2, width=2*S)
        d.line([(ccx, ccy-8*S),(ccx, ccy+8*S)], fill=c2, width=2*S)
        # diagonale architecturale
        d.line([(icon_cx-50*S, icon_cy+30*S),(icon_cx+50*S, icon_cy-52*S)],
               fill=c2, width=2*S)
        # door outline
        d.rectangle([icon_cx-8*S, by+bh2-20*S,
                     icon_cx+8*S, by+bh2], outline=c1, width=lw)
        d.rectangle([bx+8*S, by+6*S, bx+18*S, by+16*S], outline=c2, width=2*S)

    elif style == 2:
        # ── Toit chevron minimaliste ───────────────────────────────────
        # gros chevron
        d.polygon([
            (icon_cx,        icon_cy-52*S),
            (icon_cx-52*S,   icon_cy+10*S),
            (icon_cx-36*S,   icon_cy+10*S),
            (icon_cx,        icon_cy-26*S),
            (icon_cx+36*S,   icon_cy+10*S),
            (icon_cx+52*S,   icon_cy+10*S),
        ], fill=c1)
        # petit chevron accent
        d.polygon([
            (icon_cx,        icon_cy+16*S),
            (icon_cx-28*S,   icon_cy+42*S),
            (icon_cx-16*S,   icon_cy+42*S),
            (icon_cx,        icon_cy+28*S),
            (icon_cx+16*S,   icon_cy+42*S),
            (icon_cx+28*S,   icon_cy+42*S),
        ], fill=c2)

    elif style == 3:
        # ── Monogramme C + toit ───────────────────────────────────────
        R = 38*S; thick = 13*S
        cx2, cy2 = icon_cx, icon_cy-2*S
        # disque plein
        d.ellipse([cx2-R, cy2-R, cx2+R, cy2+R], fill=c1)
        # découpe intérieure
        ri = R - thick
        d.ellipse([cx2-ri, cy2-ri, cx2+ri, cy2+ri], fill=bg)
        # cache pour ouvrir le C à droite
        d.rectangle([cx2-2*S, cy2-R-2*S, cx2+R+2*S, cy2+R+2*S], fill=bg)
        # Petit toit dans l'ouverture
        tx2 = cx2 + ri - 2*S
        d.polygon([
            (tx2+6*S,  cy2-14*S),
            (tx2-6*S,  cy2+2*S),
            (tx2+18*S, cy2+2*S),
        ], fill=c2)
        # trait de toit au-dessus du C
        d.line([
            (cx2-R+2*S, cy2-R+2*S),
            (cx2,       cy2-R-14*S),
            (cx2+R-2*S, cy2-R+2*S),
        ], fill=c2, width=4*S)

    # ── Texte ────────────────────────────────────────────────────────────
    tx = x + int(w*0.41)
    ty = y + h//2 - 18*S
    d.text((tx, ty),        "Confort Energy",          font=F_LG, fill=tm)
    d.text((tx, ty+20*S),   "Votre confort,",           font=F_SM, fill=ts)
    d.text((tx, ty+30*S),   "notre métier",             font=F_SM, fill=ts)

# ── Draw grid ─────────────────────────────────────────────────────────────
for ri, sname in enumerate(STYLES):
    row_y = HDR + GAP + ri*(CH+ROW_LBL+GAP)
    # row label strip
    d.rectangle([0, row_y, TOTAL_W, row_y+2*S], fill=(200,208,215))
    for ci, pal in enumerate(PALS):
        cx = GAP + ci*(CW+GAP)
        logo_cell(d, cx, row_y+4*S, CW, CH, ri, pal)
        # cell label under card
        d.text((cx+CW//2, row_y+4*S+CH+6*S),
               f"Style {ri+1}  —  {pal[0]}",
               font=F_LAB, fill=(80,95,110), anchor="mm")

# Style labels left margin
for ri, sname in enumerate(STYLES):
    row_y = HDR + GAP + ri*(CH+ROW_LBL+GAP)
    cx = TOTAL_W//2
    d.text((cx, row_y-1*S), sname,
           font=F_ROW, fill=(40,60,80), anchor="mm")

img.save("logo_propositions.png", "PNG")
print("OK", img.size)
