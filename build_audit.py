# -*- coding: utf-8 -*-
"""Génère un PNG haute résolution : audit complet du site Confort Energy."""
from PIL import Image, ImageDraw, ImageFont

# ---------- Palette ----------
PAGE   = (244, 246, 248)
CARD   = (255, 255, 255)
INK    = (20, 37, 58)      # navy de marque
TEAL   = (44, 92, 92)      # petrole de marque
MUTED  = (91, 107, 122)
LINE   = (220, 227, 232)
OK     = (39, 158, 91)
BAD    = (210, 75, 75)
WARN   = (224, 163, 44)
WHITE  = (255, 255, 255)

S = 2  # facteur haute résolution
W = 1300 * S

# ---------- Fonts ----------
FD = "/usr/share/fonts/truetype/dejavu/"
def f(name, sz): return ImageFont.truetype(FD + name, sz * S)
F_H1   = f("DejaVuSans-Bold.ttf", 34)
F_H2   = f("DejaVuSans-Bold.ttf", 21)
F_H3   = f("DejaVuSans-Bold.ttf", 15)
F_B    = f("DejaVuSans.ttf", 13)
F_BB   = f("DejaVuSans-Bold.ttf", 13)
F_S    = f("DejaVuSans.ttf", 11)
F_SB   = f("DejaVuSans-Bold.ttf", 11)
F_MONO = f("DejaVuSansMono.ttf", 12)
F_TINY = f("DejaVuSans.ttf", 10)
F_BADGE= f("DejaVuSans-Bold.ttf", 10)

# ---------- Canvas (hauteur large, on rogne a la fin) ----------
H = 4200 * S
img = Image.new("RGB", (W, H), PAGE)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def tw(s, font):
    return d.textlength(s, font=font)

def rrect(x0, y0, x1, y1, r, fill=None, outline=None, width=1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r*S, fill=fill, outline=outline, width=width*S)

def badge(x, y, label, color):
    pad = 7*S
    w = tw(label, F_BADGE) + pad*2
    h = 18*S
    rrect(x, y, x+w, y+h, 9, fill=color)
    text(x+w/2, y+h/2, label, F_BADGE, WHITE, anchor="mm")
    return w

def card(x0, y0, x1, y1):
    rrect(x0+2*S, y0+3*S, x1+2*S, y1+3*S, 14, fill=(228,232,236))  # ombre
    rrect(x0, y0, x1, y1, 14, fill=CARD, outline=LINE, width=1)

M = 50 * S          # marge page
CX0, CX1 = M, W - M
y = 46 * S

# ================= HEADER =================
rrect(M, y, W-M, y+150*S, 16, fill=INK)
# bande teal a gauche
d.rectangle([M, y, M+10*S, y+150*S], fill=TEAL)
text(M+40*S, y+34*S, "AUDIT COMPLET DU SITE", F_H1, WHITE)
text(M+42*S, y+86*S, "Confort Energy", f("DejaVuSans.ttf", 22), (150,200,200))
text(W-M-40*S, y+44*S, "confortenergy.vercel.app", F_BB, (180,210,210), anchor="ra")
text(W-M-40*S, y+72*S, "Vue 2.6  ·  Vuetify 2.4", F_B, (150,170,185), anchor="ra")
text(W-M-40*S, y+100*S, "Genere le 13/06/2026", F_S, (130,150,165), anchor="ra")
y += 150*S + 34*S

# ================= helper: titre de section =================
def section_title(y, n, title, sub=""):
    d.rectangle([CX0, y, CX0+6*S, y+30*S], fill=TEAL)
    text(CX0+20*S, y-2*S, title, F_H2, INK)
    if sub:
        text(CX0+20*S, y+30*S, sub, F_S, MUTED)
        return y + 56*S
    return y + 44*S

# ================= 1. METADONNEES =================
y = section_title(y, 1, "1 · Metadonnees  <head>", "Fichier : public/index.html")
meta = [
    ("lang", '<html lang="fr">', "fr", OK, "PRESENT"),
    ("charset", "utf-8", "OK", OK, "PRESENT"),
    ("viewport", "width=device-width, initial-scale=1.0", "responsive", OK, "PRESENT"),
    ("X-UA-Compatible", "IE=edge", "obsolete (IE)", WARN, "VIEILLI"),
    ("title", "Confort Energy", "court, pas de mots-cles", WARN, "FAIBLE"),
    ("favicon", '<link rel="icon" href="logost.ico">', "logost.ico (multi-res)", OK, "PRESENT"),
    ("description", "—", "aucune meta description", BAD, "ABSENT"),
    ("keywords", "—", "aucun mot-cle", BAD, "ABSENT"),
    ("author", "—", "non defini", BAD, "ABSENT"),
    ("theme-color", "—", "non defini", BAD, "ABSENT"),
    ("canonical", "—", "aucune URL canonique", BAD, "ABSENT"),
    ("og:title / og:description", "—", "Open Graph absent", BAD, "ABSENT"),
    ("og:image", "—", "aucune image de partage", BAD, "ABSENT"),
    ("twitter:card", "—", "Twitter Cards absentes", BAD, "ABSENT"),
    ("robots / sitemap", "—", "non declares", BAD, "ABSENT"),
    ("Polices externes", "Google Fonts Roboto + MDI (CDN)", "2 requetes CDN", WARN, "EXTERNE"),
]
rowh = 35*S
ch = len(meta)*rowh + 46*S
card(CX0, y, CX1, y+ch)
ix = CX0 + 22*S
text(ix, y+14*S, "ELEMENT", F_SB, MUTED)
text(ix+230*S, y+14*S, "VALEUR / DETAIL", F_SB, MUTED)
text(CX1-22*S, y+14*S, "STATUT", F_SB, MUTED, anchor="ra")
ry = y + 40*S
for i,(k,v,note,col,st) in enumerate(meta):
    if i % 2 == 0:
        d.rectangle([CX0+8*S, ry-4*S, CX1-8*S, ry+rowh-6*S], fill=(248,250,251))
    text(ix, ry+4*S, k, F_BB, INK)
    vv = v if tw(v, F_MONO) < 360*S else v[:46]+"…"
    text(ix+230*S, ry+5*S, vv, F_MONO, (70,90,110) if v!="—" else (190,90,90))
    text(ix+230*S, ry+5*S+15*S, note, F_TINY, MUTED)
    bw = tw(st, F_BADGE)+14*S
    badge(CX1-22*S-bw, ry+2*S, st, col)
    ry += rowh
y += ch + 30*S

# ================= 2. CONTENU TEXTUEL =================
y = section_title(y, 2, "2 · Contenu textuel visible", "Composants Vue")
texts = [
    ("Titre H1", "HelloWorld.vue", '"Bienvenue sur Confort Energy"', OK, "OK"),
    ("Sous-titre", "HelloWorld.vue", '"Notre site Internet est actuellement en construction"', WARN, "EN CONSTRUCTION"),
    ("Barre de nav", "AppBar.vue", 'Logo seul — alt="Vuetify Logo" (incorrect)', BAD, "ALT ERRONE"),
    ("Message noscript", "index.html", '"...le site ... ne fonctionne pas sans Javascript..."', OK, "OK"),
    ("Theme", "vuetify.js", "Mode sombre (dark: true)", OK, "OK"),
]
ch = len(texts)*rowh + 46*S
card(CX0, y, CX1, y+ch)
text(CX0+22*S, y+14*S, "ZONE", F_SB, MUTED)
text(CX0+22*S+170*S, y+14*S, "CONTENU", F_SB, MUTED)
text(CX1-22*S, y+14*S, "STATUT", F_SB, MUTED, anchor="ra")
ry = y+40*S
for i,(z,src,c,col,st) in enumerate(texts):
    if i%2==0:
        d.rectangle([CX0+8*S, ry-4*S, CX1-8*S, ry+rowh-6*S], fill=(248,250,251))
    text(CX0+22*S, ry+4*S, z, F_BB, INK)
    text(CX0+22*S, ry+4*S+15*S, src, F_TINY, MUTED)
    text(CX0+22*S+170*S, ry+8*S, c, F_B, (70,90,110))
    bw = tw(st, F_BADGE)+14*S
    badge(CX1-22*S-bw, ry+2*S, st, col)
    ry += rowh
y += ch + 30*S

# ================= 3. IDENTITE VISUELLE =================
y = section_title(y, 3, "3 · Identite visuelle — logos, icones, favicon", "Aperçu reel de chaque fichier graphique (fond damier = transparence)")

assets = [
    ("logoce2.png", "src/assets", "1098 x 542", "Logo barre de navigation", OK, "UTILISE", "light"),
    ("logoce.png",  "src/assets", "1340 x 860", "Logo complet HD", WARN, "NON UTILISE", "light"),
    ("trowel.png",  "src/assets", "512 x 512",  "Icone truelle (BLANCHE)", WARN, "BLANC s/ sombre", "dark"),
    ("logost.ico",  "public",     "16→256",     "Favicon actif (multi-res)", OK, "FAVICON", "light"),
    ("favicon.ico", "public",     "32 x 32",    "Favicon Vue par defaut", BAD, "NON LIE", "light"),
    ("logo.svg",    "src/assets", "vectoriel",  "Logo Vuetify (template)", BAD, "RESIDU", "light"),
    ("logo.png",    "src/assets", "200 x 200",  "Logo Vue (template)", BAD, "RESIDU", "light"),
]

def load_asset(name):
    if name == "logost.ico":
        im = Image.open("public/logost.ico"); im.size  # 256
        return Image.open("public/logost.ico").convert("RGBA")
    if name == "favicon.ico":
        return Image.open("public/favicon.ico").convert("RGBA")
    if name == "logo.svg":
        return None  # rendu manuel
    return Image.open("src/assets/"+name).convert("RGBA")

def checker(box_w, box_h, dark=False):
    t = Image.new("RGBA", (box_w, box_h), (255,255,255,255))
    dd = ImageDraw.Draw(t)
    c1,c2 = ((54,68,84),(40,52,66)) if dark else ((236,240,243),(250,251,252))
    dd.rectangle([0,0,box_w,box_h], fill=c1+(255,))
    sq = 14*S
    for yy in range(0, box_h, sq):
        for xx in range(0, box_w, sq):
            if (xx//sq + yy//sq) % 2 == 0:
                dd.rectangle([xx,yy,xx+sq,yy+sq], fill=c2+(255,))
    return t

# grille 4 colonnes
cols = 4
gap = 18*S
cw = (CX1 - CX0 - gap*(cols-1)) // cols
tileh = 130*S
cardh = tileh + 86*S
rows = (len(assets)+cols-1)//cols
gridh = rows*cardh + (rows-1)*gap
for idx,(name, src, dim, usage, col, st, bg) in enumerate(assets):
    r = idx//cols; c = idx%cols
    x0 = CX0 + c*(cw+gap)
    yy0 = y + r*(cardh+gap)
    card(x0, yy0, x0+cw, yy0+cardh)
    # zone visuel
    bw = cw - 24*S
    bh = tileh
    base = checker(int(bw), int(bh), dark=(bg=="dark"))
    asset = load_asset(name)
    if name == "logo.svg":
        # rendu simplifie du logo Vuetify (V triangulaire)
        asset = Image.new("RGBA", (200,200), (0,0,0,0))
        da = ImageDraw.Draw(asset)
        da.polygon([(20,30),(100,170),(180,30),(150,30),(100,110),(50,30)], fill=(24,103,192,255))
        da.polygon([(50,30),(100,110),(150,30),(120,30),(100,70),(80,30)], fill=(123,198,255,255))
    # fit asset dans la tuile
    aw, ah = asset.size
    scale = min((bw-26*S)/aw, (bh-26*S)/ah)
    nw, nh = max(1,int(aw*scale)), max(1,int(ah*scale))
    rs = asset.resize((nw, nh), Image.LANCZOS)
    base.alpha_composite(rs, ((int(bw)-nw)//2, (int(bh)-nh)//2))
    img.paste(base.convert("RGB"), (int(x0+12*S), int(yy0+12*S)))
    d.rounded_rectangle([x0+12*S, yy0+12*S, x0+12*S+bw, yy0+12*S+bh], radius=6*S, outline=LINE, width=1*S)
    # textes
    tyb = yy0+12*S+bh+10*S
    text(x0+16*S, tyb, name, F_H3, INK)
    text(x0+16*S, tyb+20*S, src+"  ·  "+dim, F_TINY, MUTED)
    text(x0+16*S, tyb+36*S, usage, F_S, (70,90,110))
    bw2 = tw(st, F_BADGE)+12*S
    badge(x0+cw-12*S-bw2, tyb-2*S, st, col)
y += gridh + 30*S

# ================= 4. SYNTHESE / RECOMMANDATIONS =================
y = section_title(y, 4, "4 · Synthese & recommandations prioritaires")
recos = [
    (BAD, "SEO critique", "Ajouter meta description, og:title, og:description et og:image (image de partage) — totalement absents."),
    (BAD, "Partage social", "Aucune og-image : les liens partages (Facebook, LinkedIn, WhatsApp) n'afficheront aucun visuel."),
    (BAD, "Accessibilite", 'AppBar.vue : alt="Vuetify Logo" au lieu de "Confort Energy" sur le logo principal.'),
    (BAD, "Nettoyage", "Supprimer les residus du template : logo.png, logo.svg, favicon.ico (non lie)."),
    (WARN,"Favicon", "logost.ico est le favicon actif (bien, multi-resolution). favicon.ico n'est reference nulle part."),
    (WARN,"Icone truelle", "trowel.png est blanche : visible uniquement sur le theme sombre. Prevoir une variante foncee."),
    (WARN,"Contenu", "Site en mode 'en construction' : une seule page, pas de contenu de services/contact reel."),
    (WARN,"Performance", "Polices chargees via CDN externe (Google Fonts + MDI) : envisager l'auto-hebergement."),
    (OK,  "Bases OK", "lang=fr, viewport responsive, charset utf-8, favicon multi-resolution, message noscript present."),
]
lh = 40*S
ch = len(recos)*lh + 28*S
card(CX0, y, CX1, y+ch)
ry = y+18*S
for col,t1,t2 in recos:
    d.ellipse([CX0+22*S, ry+5*S, CX0+22*S+12*S, ry+17*S], fill=col)
    text(CX0+48*S, ry, t1, F_BB, INK)
    text(CX0+48*S+150*S, ry, t2, F_B, (70,90,110))
    ry += lh
y += ch + 24*S

# pied
text(W/2, y+4*S, "Audit genere automatiquement a partir du code source — Confort Energy / Vue 2 · Vuetify",
     F_S, MUTED, anchor="ma")
y += 40*S

# ---------- rogne ----------
final = img.crop((0, 0, W, y))
final.save("audit_confortenergy.png", "PNG")
print("OK", final.size)
PY=1
