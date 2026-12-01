"""Vidéo verticale « Offre de Noël » (1080x1920, 25 i/s) pour le carrousel Moast."""
import math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 25
SRC = sys.argv[1]
OUT = sys.argv[2]
FD = '/usr/share/fonts/opentype/inter/'
def F(w, s): return ImageFont.truetype(FD + 'Inter-' + w + '.otf', s)

NUIT = (10, 19, 48)
NUIT2 = (22, 38, 92)
OR = (255, 216, 77)
ROUGE = (200, 16, 46)
BLANC = (255, 255, 255)
GRIS = (200, 208, 230)

def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

# ---------- fond dégradé + halo ----------
def fond():
    bg = Image.new('RGB', (W, H), NUIT)
    d = ImageDraw.Draw(bg)
    for y in range(H):
        k = y / H
        c = tuple(int(NUIT[i] * (1 - k * 0.35) + NUIT2[i] * k * 0.35) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    halo = Image.new('L', (W, H), 0)
    ImageDraw.Draw(halo).ellipse((W * 0.5 - 520, 520, W * 0.5 + 520, 1560), fill=90)
    halo = halo.filter(ImageFilter.GaussianBlur(160))
    bg.paste(Image.new('RGB', (W, H), (60, 90, 190)), (0, 0), halo)
    return bg
FOND = fond()

# ---------- guirlande ----------
def guirlande(img, t):
    d = ImageDraw.Draw(img)
    pts = []
    for x in range(-20, W + 21, 6):
        y = 34 + 22 * math.sin(x / W * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=(40, 70, 40), width=5)
    cols = [ROUGE, OR, (60, 170, 90), (90, 160, 255)]
    for i, x in enumerate(range(40, W, 90)):
        y = 34 + 22 * math.sin(x / W * math.pi * 3) + 16
        on = 0.55 + 0.45 * math.sin(t * 4 + i * 1.7)
        c = cols[i % 4]
        c = tuple(int(v * (0.5 + 0.5 * on)) for v in c)
        d.ellipse((x - 11, y - 11, x + 11, y + 15), fill=c)

# ---------- neige ----------
random.seed(7)
FLOCONS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(2, 7), random.uniform(40, 120), random.uniform(0, 6.28)) for _ in range(90)]
def neige(img, t):
    d = ImageDraw.Draw(img, 'RGBA')
    for x0, y0, r, v, ph in FLOCONS:
        y = (y0 + v * t) % (H + 20) - 10
        x = x0 + 18 * math.sin(t * 0.8 + ph)
        a = int(110 + 25 * r)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, min(a, 255)))

# ---------- texte ----------
def wrap(txt, font, maxw):
    mots, lignes, cur = txt.split(' '), [], ''
    for m in mots:
        essai = (cur + ' ' + m).strip()
        if font.getlength(essai) <= maxw: cur = essai
        else: lignes.append(cur); cur = m
    lignes.append(cur)
    return lignes

def calque_texte(lignes_spec, maxw=940, align='center', interligne=1.12):
    """lignes_spec: liste de (texte, police, couleur, espace_avant)."""
    rendu = []
    for txt, font, col, avant in lignes_spec:
        for j, l in enumerate(wrap(txt, font, maxw)):
            rendu.append((l, font, col, avant if j == 0 else 0))
    hauteur = sum(int(f.size * interligne) + a for _, f, _, a in rendu)
    lay = Image.new('RGBA', (W, hauteur + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    y = 0
    for l, f, c, a in rendu:
        y += a
        lw = f.getlength(l)
        x = (W - lw) / 2 if align == 'center' else 70
        d.text((x, y), l, font=f, fill=c)
        y += int(f.size * interligne)
    return lay

def pastille(txt, font, fond_c, txt_c, etoile=False, pad=(34, 18)):
    tw = font.getlength(txt)
    ex = 46 if etoile else 0
    w, h = int(tw + pad[0] * 2 + ex), int(font.size + pad[1] * 2)
    lay = Image.new('RGBA', (w, h + 6), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=fond_c)
    if etoile:
        cx, cy, R, r = pad[0] + 16, h / 2, 17, 7
        pts = [(cx + (R if k % 2 == 0 else r) * math.sin(k * math.pi / 5), cy - (R if k % 2 == 0 else r) * math.cos(k * math.pi / 5)) for k in range(10)]
        d.polygon(pts, fill=OR)
    d.text((pad[0] + ex, pad[1] - font.size * 0.12), txt, font=font, fill=txt_c)
    return lay

def poser(img, lay, cx, y, t_in, t, dy=60):
    """Apparition: fondu + glissement vertical."""
    k = ease((t - t_in) / 0.6)
    if k <= 0: return
    a = lay.split()[3].point(lambda v: int(v * k))
    l2 = lay.copy(); l2.putalpha(a)
    img.paste(l2, (int(cx - lay.width / 2), int(y + dy * (1 - k))), l2)

# ---------- cartes image ----------
def carte(path, taille, rayon=44, recadre=None):
    im = Image.open(SRC + '/' + path).convert('RGB')
    if recadre: im = im.crop(recadre)
    return im, taille, rayon

def poser_carte(img, c, cx, cy, t_in, t, duree):
    im, (cw, ch), rayon = c
    k = ease((t - t_in) / 0.7)
    if k <= 0: return
    zoom = 1.0 + 0.06 * max(0.0, (t - t_in)) / duree
    iw, ih = im.size
    sw, sh = iw / zoom, ih / zoom
    box = ((iw - sw) / 2, (ih - sh) / 2, (iw + sw) / 2, (ih + sh) / 2)
    pic = im.resize((cw, ch), Image.LANCZOS, box=box)
    m = Image.new('L', (cw, ch), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=rayon, fill=int(255 * k))
    # ombre
    sh_l = Image.new('L', (cw + 80, ch + 80), 0)
    ImageDraw.Draw(sh_l).rounded_rectangle((40, 52, cw + 40, ch + 52), radius=rayon, fill=int(120 * k))
    sh_l = sh_l.filter(ImageFilter.GaussianBlur(22))
    x, y = int(cx - cw / 2), int(cy - ch / 2 + 50 * (1 - k))
    img.paste((0, 0, 0), (x - 40, y - 40), sh_l)
    img.paste(pic, (x, y), m)

# ---------- scènes ----------
T_SCENE = [0.0, 4.6, 9.2, 13.8, 18.6, 24.0]
XF = 0.45

S1 = dict(
    badge=pastille('OFFRE DE NOËL', F('ExtraBold', 46), ROUGE, BLANC, etoile=True),
    titre=calque_texte([("L'alarme la plus complète", F('ExtraBold', 68), BLANC, 0), ('sans abonnement', F('ExtraBold', 68), OR, 0)], maxw=1000),
    carte=carte('noel-vigilia.jpg', (900, 900), recadre=(0, 300, 2048, 2048 - 0)),
    bas=calque_texte([('2 caméras extérieures · sirène intérieure', F('SemiBold', 40), GRIS, 0), ('14 accessoires inclus', F('SemiBold', 40), GRIS, 4)]),
)
S1['carte'] = (S1['carte'][0].crop((0, 0, 2048, 1748)), (900, 768), 44)

S2 = dict(
    sur=pastille('CAMÉRAS', F('Bold', 34), (255, 255, 255, 38), OR),
    titre=calque_texte([('2 caméras extérieures', F('ExtraBold', 78), BLANC, 0), ('devant et derrière', F('ExtraBold', 78), OR, 0)]),
    carte=carte('gamme-camera-w503.webp', (920, 920)),
    bas=calque_texte([('W503 autonomes, sur batterie', F('SemiBold', 40), GRIS, 0), ('+ une caméra intérieure rotative', F('SemiBold', 40), GRIS, 4)]),
)

S3 = dict(
    sur=pastille('DISSUASION', F('Bold', 34), (255, 255, 255, 38), OR),
    titre=calque_texte([('Sirène intérieure', F('ExtraBold', 78), BLANC, 0), ('100 dB', F('Black', 120), (255, 92, 110), 0)]),
    carte=carte('02_puissance_100dB.webp', (920, 920)),
    bas=calque_texte([('WIS305, en plus de la sirène', F('SemiBold', 40), GRIS, 0), ('extérieure solaire', F('SemiBold', 40), GRIS, 4)]),
)

LISTE = [
    '1 centrale au choix', '5 contacteurs ouverture et vibration', '2 détecteurs de mouvement',
    '2 télécommandes', '1 sirène extérieure solaire', '1 sirène intérieure 100 dB',
    '1 caméra intérieure Full HD', '2 caméras extérieures W503',
]
def calque_liste():
    f = F('SemiBold', 44)
    lay = Image.new('RGBA', (W, len(LISTE) * 92), (0, 0, 0, 0))
    out = []
    for i, l in enumerate(LISTE):
        li = Image.new('RGBA', (W, 80), (0, 0, 0, 0))
        d = ImageDraw.Draw(li)
        d.ellipse((110, 12, 162, 64), fill=OR)
        d.line([(124, 39), (133, 49), (149, 28)], fill=NUIT, width=7, joint='curve')
        d.text((190, 10), l, font=f, fill=BLANC)
        out.append(li)
    return out
S4 = dict(
    sur=pastille('DANS LE PACK', F('Bold', 34), (255, 255, 255, 38), OR),
    titre=calque_texte([('Tout pour protéger', F('ExtraBold', 76), BLANC, 0), ('toute la maison', F('ExtraBold', 76), OR, 0)]),
    liste=calque_liste(),
)

S5 = dict(
    badge=pastille('OFFRE DE NOËL', F('ExtraBold', 46), ROUGE, BLANC, etoile=True),
    des=calque_texte([('dès', F('SemiBold', 54), GRIS, 0)]),
    prix=calque_texte([('399,90 €', F('Black', 170), OR, 0)]),
    abo=calque_texte([("0 € d'abonnement", F('ExtraBold', 64), BLANC, 0)]),
    centrales=calque_texte([('Centrale au choix', F('SemiBold', 40), GRIS, 0), ('Vigilia · Vigilia+ · Touch · Touch XL', F('Bold', 42), BLANC, 6)]),
    cta=pastille('Pack Alarme Offre de Noël', F('ExtraBold', 46), OR, NUIT, pad=(48, 26)),
    site=calque_texte([('daewoo-security.fr', F('SemiBold', 38), GRIS, 0)]),
)

def scene(n, t):
    img = FOND.copy()
    o = 200 if n == 4 else 120
    if n == 0:
        poser(img, S1['badge'], W / 2, 170 + o, 0.1, t)
        poser(img, S1['titre'], W / 2, 290 + o, 0.3, t)
        poser_carte(img, S1['carte'], W / 2, 920 + o, 0.5, t, 4.6)
        poser(img, S1['bas'], W / 2, 1360 + o, 1.0, t)
    elif n in (1, 2):
        S = S2 if n == 1 else S3
        poser(img, S['sur'], W / 2, 170 + o, 0.1, t)
        poser(img, S['titre'], W / 2, 270 + o, 0.25, t)
        y_c = 990 if n == 1 else 1030
        poser_carte(img, S['carte'], W / 2, y_c + o, 0.45, t, 4.6)
        poser(img, S['bas'], W / 2, (1530 if n == 1 else 1570) + o, 0.9, t)
    elif n == 3:
        poser(img, S4['sur'], W / 2, 170 + o, 0.1, t)
        poser(img, S4['titre'], W / 2, 270 + o, 0.25, t)
        for i, li in enumerate(S4['liste']):
            poser(img, li, W / 2, 560 + o + i * 104, 0.5 + i * 0.22, t, dy=0)
        poser(img, calque_texte([('Centrale Vigilia, Vigilia+, Touch ou Touch XL', F('Medium', 36), GRIS, 0)]), W / 2, 1440 + o, 2.4, t, dy=20)
    else:
        poser(img, S5['badge'], W / 2, 300 + o, 0.1, t)
        poser(img, S5['des'], W / 2, 470 + o, 0.3, t)
        poser(img, S5['prix'], W / 2, 540 + o, 0.4, t)
        poser(img, S5['abo'], W / 2, 770 + o, 0.8, t)
        poser(img, S5['centrales'], W / 2, 930 + o, 1.1, t)
        # pulsation légère du bouton
        if t > 1.5:
            s = 1 + 0.03 * math.sin((t - 1.5) * 4)
            c = S5['cta'].resize((int(S5['cta'].width * s), int(S5['cta'].height * s)), Image.LANCZOS)
        else:
            c = S5['cta']
        poser(img, c, W / 2, 1160 + o - (c.height - S5['cta'].height) / 2, 1.4, t)
        poser(img, S5['site'], W / 2, 1320 + o, 1.7, t)
    return img

def frame(t):
    for n in range(5):
        a, b = T_SCENE[n], T_SCENE[n + 1]
        if a <= t < b:
            img = scene(n, t - a + (1.7 if n == 0 else 0))
            if n < 4 and t > b - XF:
                k = (t - (b - XF)) / XF
                img = Image.blend(img, scene(n + 1, t - b + XF * 0), k)
            break
    else:
        img = scene(4, t - T_SCENE[4])
    neige(img, t)
    guirlande(img, t)
    return img

if __name__ == '__main__':
    if len(sys.argv) > 3:
        for t in map(float, sys.argv[3].split(',')):
            frame(t).save(OUT.replace('.mp4', '') + '-%05.2f.jpg' % t, quality=85)
        sys.exit()
    total = T_SCENE[-1]
    n = int(total * FPS)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
                          '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print('ok', n, 'images')
