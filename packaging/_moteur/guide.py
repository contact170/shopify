#!/usr/bin/env python3
"""Guide d'installation rapide Daewoo (livret A5, français + anglais), sur le modèle du guide W512MW.

Usage :
  python3 guide.py <dossier_produit>              → PDF numérique + PDF d'impression (fond perdu 3 mm, CMJN) + dossier fournisseur
                                                   (fiche d'impression anglais / chinois suivie du PDF d'impression) + aperçus
  python3 guide.py <dossier_produit> --brouillon  → PDF numérique et aperçus seulement
  python3 guide.py <dossier_produit> --source guide_complet  → contenu et livrables dans <dossier_produit>/guide_complet/
                                                   (deuxième version du guide, par exemple le guide complet mis en ligne)

Le contenu est dans <dossier_produit>/guide/contenu.json : une liste de pages par langue, chaque page étant
« couverture », « dos » ou une suite de blocs (barre, p, puces, num, etape, telephones, image, encadre,
emballage, entretien, garantie, deee, ce, raccordement, perçage, figure (photo annotée), tel_texte (capture + texte), image_texte (illustration + texte), images (illustrations
côte à côte), photo_a_venir, legende, svg (schéma intégré), ce_simple (déclaration UE simplifiée), qr (QR code et texte), espace).
Les informations à confirmer s'écrivent entre {{…}} : elles s'affichent en orange et bloquent le PDF d'impression.
Livrables écrits dans <dossier_produit>/guide/.

Petit format (notice d'accessoire) : clé « format » de contenu.json = {largeur, hauteur (mm, format fini), echelle (les cotes
des blocs, pensées pour l'A5, sont multipliées par cette valeur), marges [latérale, haute, basse] (en cotes A5), securite (mm)}.
Pages « couverture_simple » et « dos_infos » pour ces formats. Clés facultatives : « css » (règles ajoutées), « fichier »
(préfixe des livrables, « guide » par défaut) et « impression » (textes de la fiche d'impression : titre, consigne, format,
reliure, papier, remplace, libelles, ordre_langues).
"""
import datetime, json, os, re, sys, tempfile
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construire as K  # noqa: E402

GA = os.path.join(K.A, 'guide')
W, H = 148.0, 210.0          # format fini (A5 par défaut)
Z = 1.0                      # échelle : les blocs sont dessinés en cotes A5, puis réduits (zoom CSS) pour un petit format
WD, HD = W, H                # format en cotes de dessin (W / Z, H / Z)
MX, MT, MB = 9.0, 8.4, 9.0   # marges latérales, haute, basse (cotes de dessin)
SECU = 5.0                   # zone de sécurité contrôlée (mm, format fini)
NAVY, BLEU, TXT = '#1E3256', '#335694', '#1A1A1A'


def configurer(contenu):
    """Format du livret : A5 par défaut, ou clé « format » de contenu.json pour une petite notice."""
    global W, H, Z, WD, HD, MX, MT, MB, SECU
    f = contenu.get('format') or {}
    W, H = float(f.get('largeur', 148)), float(f.get('hauteur', 210))
    Z = float(f.get('echelle', 1))
    WD, HD = W / Z, H / Z
    MX, MT, MB = (float(x) for x in f.get('marges', (9.0, 8.4, 9.0)))
    SECU = float(f.get('securite', 5))


def u(path):
    return K.uri(path)


def t(s):
    return K.typo(s) if isinstance(s, str) else s


# ======================================================================== blocs
def barre(b, ctx):
    return (f'<div class="bar"><span>{t(b["texte"])}</span></div>')


def p(b, ctx):
    st = b.get('style', '')
    return f'<p class="chk" style="{st}">{t(b["texte"])}</p>'


def puces(b, ctx):
    items = ''.join(f'<li>{t(i)}</li>' for i in b['items'])
    return f'<ul class="chk" style="{b.get("style", "")}">{items}</ul>'


def num(b, ctx):
    items = ''.join(f'<li>{t(i)}</li>' for i in b['items'])
    return f'<ol class="chk">{items}</ol>'


def etape(b, ctx):
    if b.get('texte') and not b.get('puces') and b['titre'].rstrip().endswith(':'):
        return f'<p class="chk etape"><b>{t(b["titre"])}</b> {t(b["texte"])}</p>'
    corps = ''
    if b.get('texte'):
        corps += f'<p style="margin:0.6mm 0 0">{t(b["texte"])}</p>'
    if b.get('puces'):
        corps += '<ul style="margin:0.6mm 0 0">' + ''.join(f'<li>{t(i)}</li>' for i in b['puces']) + '</ul>'
    return f'<div class="chk etape"><b>{t(b["titre"])}</b>{corps}</div>'


def telephones(b, ctx):
    lg = ctx['langue']
    w = b.get('largeur', 30)
    cells = []
    for i, nom in enumerate(b['images']):
        # capture commune (assets/guide/app_<langue>/<nom>.jpg) ou propre au produit (chemin relatif au dossier, {langue} remplacé)
        img = (os.path.join(ctx['dossier'], nom.replace('{langue}', lg)) if '/' in nom else os.path.join(GA, f'app_{lg}', nom + '.jpg'))
        leg = b.get('legendes', [None] * len(b['images']))[i]
        cells.append(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.6mm">'
                     f'<div class="tel" style="width:{w}mm"><i></i><img src="{u(img)}"></div>'
                     + (f'<div class="leg">{t(leg)}</div>' if leg else '') + '</div>')
    return f'<div class="chk" data-nom="téléphones" style="display:flex;justify-content:center;gap:{b.get("ecart", 5)}mm;margin:{b.get("marge", "3mm 0")}">{"".join(cells)}</div>'


def tel_texte(b, ctx):
    """Une capture dans un cadre de téléphone à gauche, des blocs de texte à droite."""
    tel = telephones({'images': [b['image']], 'largeur': b.get('largeur', 22), 'ecart': 0, 'marge': '0',
                      'legendes': [b.get('legende')]}, ctx)
    corps = ''.join(BLOCS[x['t']](x, ctx) for x in b['blocs'])
    return (f'<div class="chk" data-nom="téléphone et texte" style="display:flex;gap:5mm;align-items:center;margin:{b.get("marge", "1mm 0 3mm")}">'
            f'<div style="flex:none">{tel}</div><div class="tt" style="flex:1;min-width:0">{corps}</div></div>')


def image(b, ctx):
    src = b['src'] if os.path.isabs(b['src']) else os.path.join(ctx['dossier'], b['src'])
    leg = f'<div class="leg" style="margin-top:1.5mm">{t(b["legende"])}</div>' if b.get('legende') else ''
    return (f'<div class="chk" data-nom="image" style="text-align:center;margin:{b.get("marge", "2mm 0")}">'
            f'<img src="{u(src)}" style="height:{b.get("hauteur", 40)}mm;max-width:100%;object-fit:contain">{leg}</div>')


def image_texte(b, ctx):
    """Une illustration à gauche (ou à droite avec « droite »: true), des blocs de texte à côté."""
    src = b['src'] if os.path.isabs(b['src']) else os.path.join(ctx['dossier'], b['src'])
    img = f'<div style="flex:none;width:{b.get("largeur", 28)}mm"><img src="{u(src)}" style="width:100%;display:block"></div>'
    corps = f'<div class="tt" style="flex:1;min-width:0">{"".join(BLOCS[x["t"]](x, ctx) for x in b["blocs"])}</div>'
    return (f'<div class="chk" data-nom="image et texte" style="display:flex;gap:{b.get("ecart", 5)}mm;align-items:center;margin:{b.get("marge", "1mm 0 2mm")}">'
            f'{corps + img if b.get("droite") else img + corps}</div>')


def images(b, ctx):
    """Plusieurs illustrations côte à côte, alignées en bas, chacune avec sa légende : items = [{src, hauteur, legende}]."""
    cells = []
    for it in b['items']:
        src = it['src'] if os.path.isabs(it['src']) else os.path.join(ctx['dossier'], it['src'])
        leg = f'<div class="leg" style="margin-top:1.5mm">{t(it["legende"])}</div>' if it.get('legende') else ''
        cells.append(f'<div style="text-align:center"><img src="{u(src)}" style="height:{it.get("hauteur", 35)}mm;display:block;margin:0 auto">{leg}</div>')
    return (f'<div class="chk" data-nom="images" style="display:flex;justify-content:center;align-items:flex-end;gap:{b.get("ecart", 12)}mm;margin:{b.get("marge", "2mm 0")}">'
            f'{"".join(cells)}</div>')


def figure(b, ctx):
    """Photo annotée : recadrage (cadre = [x, y, l, h] en pixels de l'image), masques blancs sur les légendes
    d'origine, puis nouvelles légendes [x, y, texte, ancrage start|middle|end] dans la langue de la page."""
    src = b['src'] if os.path.isabs(b['src']) else os.path.join(ctx['dossier'], b['src'])
    iw, ih = Image.open(src).size
    x, y, w, h = b.get('cadre', [0, 0, iw, ih])
    masques = ''.join(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" fill="#fff"/>' for mx, my, mw, mh in b.get('masques', []))
    labels = ''.join(f'<text x="{lx}" y="{ly}" text-anchor="{a}">{t(txt)}</text>' for lx, ly, txt, a in b.get('labels', []))
    leg = f'<div class="leg" style="margin-top:1mm;text-align:center">{t(b["legende"])}</div>' if b.get('legende') else ''
    return (f'<div class="chk" data-nom="figure" style="margin:{b.get("marge", "2mm 0")}">'
            f'<svg viewBox="{x} {y} {w} {h}" style="width:{b.get("largeur", 100)}%;display:block;margin:0 auto">'
            f'<image href="{u(src)}" width="{iw}" height="{ih}"/>{masques}'
            f'<g font-family="Poppins" font-size="{b.get("taille", 28)}" fill="#333">{labels}</g></svg>{leg}</div>')


def legende(b, ctx):
    return f'<div class="leg chk" style="text-align:center;{b.get("style", "")}">{t(b["texte"])}</div>'


def svg(b, ctx):
    """Schéma SVG intégré à la page (ses textes prennent la police du guide) : les marqueurs [[clé]] du fichier
    sont remplacés par b["textes"][clé], dans la langue de la page."""
    src = b['src'] if os.path.isabs(b['src']) else os.path.join(ctx['dossier'], b['src'])
    code = open(src, encoding='utf-8').read()
    code = re.sub(r'<\?xml.*?\?>', '', code)
    for k, v in (b.get('textes') or {}).items():
        code = code.replace(f'[[{k}]]', t(v))
    code = code.replace('<svg ', f'<svg style="width:{b.get("largeur", 100)}%;display:block;margin:0 auto" ', 1)
    leg = f'<div class="leg" style="margin-top:1mm;text-align:center">{t(b["legende"])}</div>' if b.get('legende') else ''
    return f'<div class="chk" data-nom="schéma" style="margin:{b.get("marge", "2mm 0")}">{code}{leg}</div>'


def encadre(b, ctx):
    tit = f'<b style="color:{BLEU}">{t(b["titre"])}</b> ' if b.get('titre') else ''
    return f'<div class="chk encadre">{K.icon(b.get("icone", "info"), 5, BLEU, 0.35) if b.get("icone") else ""}<div>{tit}{t(b["texte"])}</div></div>'


def espace(b, ctx):
    return f'<div style="height:{b.get("h", 4)}mm;flex:{b.get("flex", "none")}"></div>'


def emballage(b, ctx):
    src = os.path.join(ctx['dossier'], ctx['P']['image'])
    items = ''.join(f'<li>{t(i)}</li>' for i in b['items'])
    return (f'<div class="chk" data-nom="emballage" style="display:flex;align-items:center;gap:6mm;margin:3mm 0 1mm">'
            f'<div style="flex:none;text-align:center;width:46mm"><img src="{u(src)}" style="height:{b.get("hauteur", 52)}mm">'
            f'<div class="leg">{t(b["legende"])}</div></div>'
            f'<ul style="flex:1;margin:0">{items}</ul></div>')


def picto_croix(ok):
    if ok:
        return ('<svg viewBox="0 0 40 40" style="position:absolute;right:-3mm;bottom:-2mm;width:11mm;height:11mm">'
                '<path d="M5 22 L15 32 L36 8" fill="none" stroke="#1E9E3A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return ('<svg viewBox="0 0 40 40" style="position:absolute;right:-3mm;bottom:-2mm;width:10mm;height:10mm">'
            '<path d="M8 8 L32 32 M32 8 L8 32" stroke="#E2231A" stroke-width="6.5" stroke-linecap="round"/></svg>')


def entretien(b, ctx):
    cells = ''.join(f'<div style="position:relative;width:{w}mm"><img src="{u(os.path.join(GA, n + ".png"))}" style="width:100%;display:block">{picto_croix(ok)}</div>'
                    for n, w, ok in [('produit_chimique', 22, False), ('aerosol', 13, False), ('chiffon', 24, True)])
    return f'<div class="chk" data-nom="pictos entretien" style="display:flex;justify-content:center;align-items:flex-end;gap:10mm;margin:6mm 0 2mm">{cells}</div>'


def garantie(b, ctx):
    return (f'<div class="chk" data-nom="badge garantie" style="display:flex;justify-content:center;align-items:center;gap:3mm;margin-top:auto">'
            f'<img src="{u(os.path.join(GA, "bouclier.png"))}" style="height:{b.get("icone", 30)}mm">'
            f'<div style="font-size:{b.get("taille", 15)}mm;font-weight:300;letter-spacing:-0.02em;line-height:1">{t(b["texte"])}</div></div>'
            f'<div class="chk" style="text-align:right;font-size:2.3mm;margin-top:3mm">{t(b["note"])}</div>')


def deee(b, ctx):
    return (f'<div class="chk" data-nom="DEEE" style="display:flex;gap:{b.get("ecart", 8)}mm;align-items:center;margin:{b.get("marge", "4mm 0 2mm")}">'
            f'<div style="width:{b.get("largeur", 30)}mm;display:flex;justify-content:center;flex:none">{K.trace_svg("weee", b.get("logo", 22), "#000")[0]}</div>'
            f'<p style="margin:0">{t(b["texte"])}</p></div>')


def ce_simple(b, ctx):
    """Déclaration UE simplifiée (RED, annexe VII) : logo CE à gauche, paragraphes à droite."""
    corps = ''.join(f'<p style="margin:0 0 1.6mm">{t(x)}</p>' for x in b['textes'])
    return (f'<div class="chk" data-nom="CE" style="display:flex;gap:{b.get("ecart", 5)}mm;align-items:flex-start;margin:{b.get("marge", "1mm 0 2mm")}">'
            f'<div style="flex:none;padding-top:0.8mm">{K.trace_svg("ce", b.get("logo", 12), "#000")[0]}</div>'
            f'<div class="tt" style="flex:1;min-width:0">{corps}</div></div>')


def qr(b, ctx):
    """QR code (vectoriel) à gauche, titre et texte à droite (ex. lien vers le guide complet en ligne)."""
    import segno
    m = [list(r) for r in segno.make(b['url'], error='m', micro=False).matrix]
    n, s = len(m), b.get('taille', 20)
    d = ''.join(f'M{x} {y}h1v1h-1z' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    code = (f'<svg viewBox="-3 -3 {n + 6} {n + 6}" shape-rendering="crispEdges" style="width:{s}mm;height:{s}mm;display:block;background:#fff">'
            f'<path d="{d}" fill="#000"/></svg>')   # zone de silence de 3 modules, fond blanc
    tit = f'<b style="color:{BLEU};display:block;margin-bottom:0.8mm">{t(b["titre"])}</b>' if b.get('titre') else ''
    return (f'<div class="chk encadre" data-nom="QR code" style="align-items:center;gap:{b.get("ecart", 4)}mm;margin:{b.get("marge", "1mm 0 2mm")}">'
            f'<div style="flex:none">{code}</div>'
            f'<div style="flex:1;min-width:0">{tit}{t(b.get("texte", ""))}</div></div>')


def normes_html(n):
    """Normes appliquées : texte simple, ou liste [titre, ligne, ligne…] affichée alignée à gauche en petit corps."""
    if isinstance(n, str):
        return f'<p class="chk" style="margin-top:1mm">{t(n)}</p>'
    items = ''.join(f'<li style="text-align:left;margin-bottom:0.6mm">{t(x)}</li>' for x in n[1:])
    return (f'<div class="chk" data-nom="normes" style="margin:1mm 0 2.6mm;font-size:2.55mm;line-height:1.38">{t(n[0])}'
            f'<ul style="margin:0.6mm 0 0">{items}</ul></div>')


def ce(b, ctx):
    lignes = ''.join(f'<div style="display:flex;justify-content:space-between;gap:3mm"><span>{t(n)}</span><span style="white-space:nowrap">{t(v)}</span></div>'
                     for n, v in b['directives'])
    sig = os.path.join(GA, 'signature.png')
    return (f'<div class="chk" data-nom="CE" style="display:flex;gap:8mm;align-items:flex-start;margin:3mm 0 2mm">'
            f'<div style="width:30mm;display:flex;justify-content:center;flex:none;padding-top:2mm">{K.trace_svg("ce", 15, "#000")[0]}</div>'
            f'<div style="flex:1"><p style="margin:0 0 1.5mm">{t(b["texte"])}</p>{lignes}</div></div>'
            + normes_html(b['normes']) +
            f'<p class="chk">{t(b["radio"])}</p>'
            + (f'<p class="chk">{t(b["complet"])}</p>' if b.get('complet') else '') +
            f'<p class="chk" style="margin-bottom:0">{t(b["signataire"])}</p>'
            f'<img class="chk" data-nom="signature" src="{u(sig)}" style="height:18mm;width:auto;align-self:flex-start;margin:0.5mm 0 0.5mm 2mm">'
            f'<p class="chk" style="margin-top:0">{t(b["date"])}</p>')


def noeud(icone, label, accent=False):
    bg = BLEU if accent else '#E9EEF7'
    col = '#fff' if accent else BLEU
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.2mm;width:22mm;flex:none">'
            f'<div style="width:13mm;height:13mm;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center">{K.icon(icone, 7.2, col, 0.32)}</div>'
            f'<div style="font-size:2.35mm;font-weight:500;text-align:center;line-height:1.2">{t(label)}</div></div>')


def lien(label, style='solid'):
    trait = (f'border-top:0.5mm {style} {BLEU}' if style != 'wifi' else '')
    inner = (K.icon('wifi', 5, BLEU, 0.35) if style == 'wifi' else '')
    return (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;margin-top:5.2mm;min-width:8mm">'
            f'<div style="width:100%;{trait};display:flex;justify-content:center;{"margin-top:-2.6mm" if style == "wifi" else ""}">{inner}</div>'
            f'<div style="font-size:2.1mm;color:#555;text-align:center;margin-top:0.8mm;line-height:1.2">{t(label)}</div></div>')


def raccordement(b, ctx):
    out = []
    for opt in b['options']:
        chaine = []
        for i, el in enumerate(opt['schema']):
            if el[0] == 'noeud':
                chaine.append(noeud(el[1], el[2], len(el) > 3 and el[3]))
            else:
                chaine.append(lien(el[2], el[1]))
        out.append(f'<div class="chk option" data-nom="{opt["titre"][:30]}">'
                   f'<div style="display:flex;align-items:baseline;gap:2mm"><span class="pastille">{t(opt["numero"])}</span>'
                   f'<b style="font-size:3.4mm">{t(opt["titre"])}</b></div>'
                   f'<p style="margin:1.5mm 0 3mm">{t(opt["texte"])}</p>'
                   f'<div style="display:flex;align-items:flex-start;padding:0 2mm">{"".join(chaine)}</div></div>')
    return ''.join(out)


def percage(b, ctx):
    lab = b['labels']
    blanc = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>'
                    for x, y, w, h in [(300, 30, 168, 36), (398, 64, 70, 34), (296, 200, 128, 62), (492, 206, 64, 40)])
    txt = (f'<text x="466" y="57" text-anchor="end">{lab[0]}</text><text x="464" y="91" text-anchor="end">{lab[1]}</text>'
           f'<text x="420" y="229" text-anchor="end">{lab[2]}</text><text x="498" y="234">{lab[3]}</text>')
    return (f'<div class="chk" data-nom="schéma perçage" style="margin:{b.get("marge", "3mm 0")}">'
            f'<svg viewBox="0 0 750 281" style="width:100%;display:block"><image href="{u(os.path.join(GA, "percage.png"))}" width="750" height="281"/>'
            f'{blanc}<g font-family="Poppins" font-size="22" fill="#333">{txt}</g></svg></div>')


def photo_a_venir(b, ctx):
    src = b.get('src')
    if src and os.path.exists(os.path.join(ctx['dossier'], src)):
        return image({'src': src, 'hauteur': b.get('hauteur', 70), 'legende': b.get('legende')}, ctx)
    return (f'<div class="chk" data-nom="photo à venir" style="height:{b.get("hauteur", 70)}mm;border:0.5mm dashed #D46B08;border-radius:2mm;'
            f'display:flex;align-items:center;justify-content:center;text-align:center;color:#D46B08;font-size:3mm;margin:4mm 0;padding:0 8mm">{t(b["texte"])}</div>')


BLOCS = {'barre': barre, 'p': p, 'puces': puces, 'num': num, 'etape': etape, 'telephones': telephones, 'image': image,
         'encadre': encadre, 'espace': espace, 'emballage': emballage, 'entretien': entretien, 'garantie': garantie,
         'deee': deee, 'ce': ce, 'raccordement': raccordement, 'percage': percage, 'photo_a_venir': photo_a_venir, 'figure': figure, 'tel_texte': tel_texte,
         'legende': legende, 'image_texte': image_texte, 'images': images, 'svg': svg, 'ce_simple': ce_simple, 'qr': qr}


# ======================================================================== pages
def chevrons(w, color='#fff'):
    pts = ''.join(f'<polygon points="{x},0 {x + 14},0 {x + 34},20 {x + 14},40 {x},40 {x + 20},20" fill="{color}"/>' for x in (0, 24, 48))
    return f'<svg viewBox="0 0 82 40" style="width:{w}mm;height:{w * 40 / 82:.2f}mm;display:block">{pts}</svg>'


def couverture(pg, ctx, b):
    P = ctx['P']
    haut, bas, gauche = 27.6, 136.4, 102.0
    prod = os.path.join(ctx['dossier'], P['image'])
    return f'''
<div style="position:absolute;left:0;top:0;right:0;height:{b + haut}mm;background:{NAVY}"></div>
<div style="position:absolute;right:{b + 9}mm;top:{b + 9.2}mm">{K.logo(50, '#fff')}</div>
<div style="position:absolute;left:0;right:0;top:{b + haut}mm;height:{bas - haut}mm;overflow:hidden">
  <img src="{u(os.path.join(GA, 'couverture_fond.jpg'))}" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{pg.get('cadrage', '20% 50%')}">
  <img src="{u(prod)}" style="position:absolute;right:{b + pg.get('produit_droite', 8)}mm;top:{pg.get('produit_haut', 12)}mm;height:{pg.get('produit_hauteur', 86)}mm;filter:drop-shadow(1.5mm 2.5mm 2.5mm rgba(0,0,0,.35))">
</div>
<div style="position:absolute;left:0;top:{b + bas}mm;width:{b + gauche}mm;bottom:0;background:{NAVY}"></div>
<div class="chk" data-nom="titre couverture" style="position:absolute;left:{b + 6}mm;top:{b + bas + 9}mm;width:{gauche - 12}mm;text-align:center;color:#fff">
  <div style="font-size:8.6mm;font-weight:700;line-height:1.08">{t(pg['titre'])}</div>
  <div style="font-size:2.9mm;font-weight:500;letter-spacing:0.12em;margin-top:3.4mm;color:#C9D6EE">{t(pg['sous_titre'])}</div>
  <div style="display:flex;justify-content:center;margin-top:4.5mm">{chevrons(19)}</div>
</div>
<div class="chk" data-nom="site" style="position:absolute;left:{b + 10}mm;width:{gauche - 20}mm;top:{b + 196}mm;text-align:center;color:#fff;font-size:3.3mm">www.daewoo-security.fr</div>
<div style="position:absolute;left:{b + gauche}mm;top:{b + bas}mm;right:0;bottom:0;background:#fff;overflow:hidden">
  <div style="position:absolute;left:4mm;top:8mm;width:44mm;height:{44 * 560 / 494:.2f}mm">
    <div style="position:absolute;left:{39 / 494 * 44 + 0.9:.2f}mm;top:{5 / 560 * 49.9 + 1.1:.2f}mm;width:{(265 - 39) / 494 * 44 - 1.8:.2f}mm;height:{(457 - 5) / 560 * 49.9 - 2.2:.2f}mm;background:#fff;border-radius:3mm"></div>
    <img src="{u(os.path.join(GA, 'main_telephone.png'))}" style="position:absolute;inset:0;width:100%;height:100%">
    <div style="position:absolute;left:{39 / 494 * 44 + 0.9:.2f}mm;top:{5 / 560 * 49.9 + 1.1:.2f}mm;width:{(265 - 39) / 494 * 44 - 1.8:.2f}mm;height:{(457 - 5) / 560 * 49.9 - 2.2:.2f}mm;display:flex;align-items:center;justify-content:center">
      <img src="{u(os.path.join(K.A, 'app_icon.png'))}" style="width:9.5mm;height:9.5mm;border-radius:1.6mm"></div>
  </div>
</div>'''


def dos(pg, ctx, b):
    return f'''
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#2C4A80,#1F3459)"></div>
<div class="chk" data-nom="dos" style="position:absolute;left:{b + 20}mm;width:{WD - 40}mm;top:{b + 72}mm;display:flex;flex-direction:column;align-items:center;gap:7mm">
  <img src="{u(os.path.join(K.A, 'app_icon.png'))}" style="width:36mm;height:36mm;border-radius:4.5mm;box-shadow:1.4mm 1.4mm 0 #fff">
  {chevrons(17) if pg.get('chevrons') else ''}
  {f'<div style="color:#fff;font-weight:600;font-size:3.9mm;letter-spacing:0.02em">{t(pg["texte"])}</div>' if pg.get('texte') else ''}
</div>'''


def couverture_simple(pg, ctx, b):
    """Couverture d'une petite notice : bandeau avec le logo, illustration sur fond clair, titre sur fond bleu nuit.
    Cotes de dessin : bandeau, image (hauteur du fond clair), produit_hauteur, logo (largeur)."""
    src = pg.get('image') or ctx['P']['image']
    src = src if os.path.isabs(src) else os.path.join(ctx['dossier'], src)
    y1 = pg.get('bandeau', 24.0)
    y2 = y1 + pg.get('hauteur_image', 42.0)
    st = pg.get('sous_titres', [])
    sous = ''.join(f'<div style="margin-top:1.2mm;font-size:3.7mm;color:#DCE4F2">{t(s)}</div>' for s in st[:1])
    sous += f'<div style="display:flex;justify-content:center;margin-top:3mm">{chevrons(9)}</div>'
    sous += ''.join(f'<div style="margin-top:2.6mm;font-size:2.55mm;font-weight:500;letter-spacing:0.12em;color:#C9D6EE">{t(s)}</div>' for s in st[1:])
    return f'''
<div style="position:absolute;left:0;top:0;right:0;height:{b + y1}mm;background:{NAVY}"></div>
<div style="position:absolute;left:0;right:0;top:{b}mm;height:{y1}mm;display:flex;align-items:center;justify-content:center"><div class="chk" data-nom="logo">{K.logo(pg.get('logo', 36), '#fff')}</div></div>
<div style="position:absolute;left:0;right:0;top:{b + y1}mm;height:{y2 - y1}mm;background:linear-gradient(180deg,#F4F6FA,#E2E8F2)"></div>
<div style="position:absolute;left:{b + MX}mm;right:{b + MX}mm;top:{b + y1}mm;height:{y2 - y1}mm;display:flex;align-items:center;justify-content:center">
  <img class="chk" data-nom="illustration" src="{u(src)}" style="height:{pg.get('produit_hauteur', 34)}mm;max-width:100%;object-fit:contain"></div>
<div style="position:absolute;left:0;right:0;top:{b + y2}mm;bottom:0;background:{NAVY}"></div>
<div class="chk" data-nom="titre couverture" style="position:absolute;left:{b + MX}mm;right:{b + MX}mm;top:{b + y2 + pg.get('titre_haut', 6)}mm;text-align:center;color:#fff">
  <div style="font-size:{pg.get('taille_titre', 5.6)}mm;font-weight:700;line-height:1.12">{t(pg['titre'])}</div>{sous}
</div>
<div class="chk" data-nom="site" style="position:absolute;left:{b + MX}mm;right:{b + MX}mm;bottom:{b + MB}mm;text-align:center;color:#fff;font-size:2.7mm">www.daewoo-security.fr</div>'''


def dos_infos(pg, ctx, b):
    """Dos d'une petite notice : logo, puis lignes d'informations (identification, importateur, contact, origine).
    lignes = [texte] ou [[texte, style CSS]] ; une ligne vide fait un espace ; « @importateur » insère l'adresse de marque.json."""
    lignes = []
    for x in pg.get('lignes', []):
        txt, st = (x, '') if isinstance(x, str) else x
        if txt == '@importateur':   # adresse de marque.json (une seule source pour tous les documents)
            lignes += [f'<div class="chk" style="{st}">{t(l)}</div>' for l in ctx['P']['importateur']]
            continue
        lignes.append(f'<div class="chk" style="{st}">{t(txt)}</div>' if txt else '<div style="height:2.4mm"></div>')
    return f'''
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#2C4A80,#1F3459)"></div>
<div style="position:absolute;left:{b + MX}mm;right:{b + MX}mm;top:{b + MT}mm;bottom:{b + MB}mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between;color:#fff;text-align:center">
  <div class="chk" data-nom="logo" style="margin-top:{pg.get('logo_haut', 4)}mm">{K.logo(pg.get('logo', 30), '#fff')}</div>
  <div style="font-size:{pg.get('taille', 2.75)}mm;line-height:1.42;color:#E4EAF5">{''.join(lignes)}</div>
  <div class="chk" data-nom="site" style="font-size:3mm;font-weight:600">www.daewoo-security.fr</div>
</div>'''


def page_blocs(pg, ctx, b):
    corps = ''.join(BLOCS[bl['t']](bl, ctx) for bl in pg['blocs'])
    return f'<div class="in" style="left:{b + MX}mm;right:{b + MX}mm;top:{b + MT}mm;bottom:{b + MB}mm">{corps}</div>'


def css(b, extra=''):
    """b : fond perdu en mm (format fini). Les blocs sont en cotes de dessin (bd = b / Z)."""
    polices = ''.join(f"@font-face{{font-family:'Poppins';font-weight:{wt};src:url('{u(os.path.join(K.A, 'polices', f'poppins-latin-{wt}-normal.woff2'))}') format('woff2');}}"
                      for wt in (300, 400, 500, 600, 700))
    pw, ph = W + 2 * b, H + 2 * b
    bd = b / Z
    return f'''{polices}
@page {{ size:{pw}mm {ph}mm; margin:0 }}
html,body {{ margin:0; padding:0; background:#fff }}
body {{ font-family:'Poppins',sans-serif; color:{TXT}; font-size:3.05mm; line-height:1.45; -webkit-print-color-adjust:exact; print-color-adjust:exact; text-rendering:geometricPrecision }}
.page {{ position:relative; width:{pw}mm; height:{ph}mm; overflow:hidden; break-after:page; background:#fff }}
.zoom {{ position:absolute; left:0; top:0; width:{pw / Z:.4f}mm; height:{ph / Z:.4f}mm; zoom:{Z:g} }}
.in {{ position:absolute; display:flex; flex-direction:column }}
.bar {{ margin:0 0 5mm calc(-{MX:g}mm - {bd:g}mm); width:calc({WD - 10:g}mm + {bd:g}mm); min-height:11.5mm; background:{BLEU}; color:#fff;
        display:flex; align-items:center; padding:1.6mm 0 1.6mm calc({bd:g}mm + 4.6mm); box-sizing:border-box; font-weight:700; font-size:4.5mm; line-height:1.15; text-transform:uppercase; flex:none }}
.bar + * {{ margin-top:0 }}
* + .bar {{ margin-top:5mm }}
p {{ margin:0 0 2.6mm; text-align:justify; hyphens:auto }}
ul, ol {{ margin:0 0 2.6mm; padding-left:6mm }}
li {{ margin-bottom:1.3mm; text-align:justify }}
.tt p, .tt li {{ text-align:left; hyphens:manual }}
.leg {{ font-style:italic; font-size:2.9mm }}
.etape {{ margin-bottom:2.8mm }}
.etape b {{ font-weight:700 }}
.tel {{ position:relative; border:0.55mm solid #2A2A2A; border-radius:3.6mm; padding:2.6mm 0.9mm 3.4mm; background:#fff; box-sizing:content-box }}
.tel i {{ position:absolute; left:50%; top:0.9mm; width:7mm; height:0.8mm; margin-left:-3.5mm; border-radius:0.4mm; background:#2A2A2A }}
.tel img {{ width:100%; aspect-ratio:9/20; object-fit:contain; object-position:top; background:#fff; display:block; border-radius:0.6mm }}
.encadre {{ display:flex; gap:2.5mm; align-items:flex-start; background:#EEF2F9; border-left:1mm solid {BLEU}; border-radius:1mm; padding:2.6mm 3mm; margin:1mm 0 3mm; font-size:2.85mm }}
.option {{ border:0.3mm solid #D5DDEB; border-radius:2mm; padding:3mm 3.5mm 3.4mm; margin-bottom:4mm }}
.pastille {{ display:inline-flex; align-items:center; justify-content:center; width:5.2mm; height:5.2mm; border-radius:50%; background:{BLEU}; color:#fff; font-weight:700; font-size:2.9mm; flex:none }}
.a-confirmer {{ color:#D46B08 !important; font-style:italic }}
{extra}'''


def html_langue(pages, ctx, b):
    out = []
    for i, pg in enumerate(pages):
        ty = pg.get('type', 'blocs')
        f = {'couverture': couverture, 'dos': dos, 'couverture_simple': couverture_simple, 'dos_infos': dos_infos}.get(ty, page_blocs)
        inner = f(pg, ctx, b / Z)
        if Z != 1:
            inner = f'<div class="zoom">{inner}</div>'
        out.append(f'<section class="page face" data-role="{ctx["langue"].upper()} p{i + 1}" data-marge="{b + SECU:g}">{inner}</section>')
    return ''.join(out)


MAG = '#EC008C'
# Fichiers d'impression : images ni réduites ni recompressées en JPEG (sinon chaque passage de Ghostscript
# ajoute des défauts de compression, visibles à l'impression sur les captures d'écran)
SANS_PERTE = ['-dDownsampleColorImages=false', '-dDownsampleGrayImages=false', '-dAutoFilterColorImages=false',
              '-dColorImageFilter=/FlateEncode', '-dAutoFilterGrayImages=false', '-dGrayImageFilter=/FlateEncode']
ANNO = "Poppins, 'Noto Sans SC', sans-serif"


def gris_en_noir(src, dst):
    """Passe les couleurs neutres (R = V = B) du PDF de Chromium en niveaux de gris : Ghostscript les convertit
    ensuite en noir seul (K), alors que les couleurs passent par le profil ICC. Le texte noir et gris
    s'imprime ainsi sur une seule plaque (pas de flou de repérage). Les images ne sont pas modifiées."""
    try:
        import pikepdf
    except ImportError:
        print('  ⚠ pikepdf absent (pip install pikepdf) : texte noir laissé en quadrichromie')
        return src
    pdf = pikepdf.open(src)
    vus = set()

    def neutres(obj):
        ops = []
        for operands, op in pikepdf.parse_content_stream(obj):
            if str(op) in ('rg', 'RG') and len(operands) == 3:
                v = [float(x) for x in operands]
                if max(v) - min(v) < 0.002:
                    op = pikepdf.Operator('g' if str(op) == 'rg' else 'G')
                    operands = [round(sum(v) / 3, 4)]
            ops.append(pikepdf.ContentStreamInstruction(operands, op))
        return pikepdf.unparse_content_stream(ops)

    def formes(res):
        for xo in ((res or {}).get('/XObject') or {}).values():
            if xo.get('/Subtype') == '/Form' and xo.objgen not in vus:
                vus.add(xo.objgen)
                xo.write(neutres(xo))
                formes(xo.get('/Resources'))

    for page in pdf.pages:
        page.obj.Contents = pdf.make_stream(neutres(page))
        formes(page.obj.get('/Resources'))
    pdf.save(dst)
    return dst


def bat(P, contenu, tmp, vignettes):
    """Fiche d'impression pour le fournisseur (A4 paysage, anglais / chinois) : vignettes des pages et consignes."""
    imp = contenu.get('impression') or {}
    n = len(vignettes)
    par_ligne = (n + 1) // 2
    x0, larg = 15.0, 267.0
    gap = 3.0
    vw = (larg - (par_ligne - 1) * gap) / par_ligne
    vh = vw * H / W
    if vh > 42:   # petit livret : vignettes limitées pour laisser la place aux consignes
        vh = 42.0
        vw = vh * W / H
    langues = {'fr': ('French', '法语'), 'en': ('English', '英语')}
    langues.update({k: tuple(v) for k, v in (imp.get('libelles') or {}).items()})
    blocs, debut, y = [], 1, 30.0
    for lg in contenu['langues']:
        nb = len(contenu[lg])
        en, cn = langues.get(lg, (lg, lg))
        blocs.append(f'<div class="abs" style="left:{x0}mm;top:{y}mm;font-size:2.9mm;font-weight:600">{en} · {cn} — pages {debut}–{debut + nb - 1}</div>')
        for i in range(nb):
            k = debut - 1 + i
            x = x0 + (i % par_ligne) * (vw + gap)
            yy = y + 4.5 + (i // par_ligne) * (vh + 6)
            blocs.append(f'<img class="abs" src="{u(vignettes[k])}" style="left:{x}mm;top:{yy}mm;width:{vw}mm;height:{vh}mm;outline:0.2mm solid #9AA3B2">'
                         f'<div class="abs" style="left:{x}mm;top:{yy + vh + 0.8}mm;width:{vw}mm;text-align:center;font-size:2.4mm;color:#555">{k + 1}</div>')
        y += 4.5 + ((nb + par_ligne - 1) // par_ligne) * (vh + 6) + 2
        debut += nb
    version = contenu.get('version')
    titre_doc = imp.get('titre', 'QUICK INSTALLATION GUIDE · 快速安装指南')
    consigne = imp.get('consigne', 'Booklet to put in each box · 每盒放入一本说明书')
    titre = (f'<div class="abs" style="left:{x0}mm;top:9mm;font-size:5mm;font-weight:600">DAEWOO {P["modele"]} — {titre_doc}</div>'
             f'<div class="abs" style="left:{x0}mm;top:16.5mm;font-size:2.9mm;color:#555">'
             + (f'Version {version} — ' if version else '') + f'{P["_date_en"]} · ' + (f'第{version}版 · ' if version else '')
             + f'{consigne}</div>')
    tot = sum(len(contenu[lg]) for lg in contenu['langues'])
    fin, fin_1 = tot + 1, len(contenu[contenu['langues'][0]])
    ordre_langues = imp.get('ordre_langues', len(contenu['langues']) > 1)
    notes = [
        (f'Finished size · 成品尺寸：{imp.get("format", "A5, 148 × 210 mm, portrait · A5竖版")}', 400),
        (f'Pages · 页数：{tot} pages including cover · 共{tot}页（含封面）', 400),
        (f'Binding · 装订：{imp.get("reliure", "saddle stitch, 2 staples · 骑马钉，2个钉")}', 400),
        ('Printing · 印刷：4-colour CMYK, both sides · 四色印刷，双面', 400),
        (f'Paper · 纸张：{imp.get("papier", "matt coated paper 105–128 g/m², cover in the same paper · 105–128克哑粉纸，封面同纸")}', 400),
        (f'Page order · 页序：page 1 = front cover, page {tot} = back cover · 第1页为封面，第{tot}页为封底', 400),
        *([(f'One single booklet in this exact page order: page {fin_1 + 1} (English cover) is inside the booklet · '
            f'一本说明书，严格按此页序：第{fin_1 + 1}页（英文封面）在册子中间', 600)] if ordre_langues else []),
        (imp.get('remplace', 'This guide replaces your manual: do not add another manual, logo or company name · 本说明书替换原说明书：请勿另加说明书、标志或公司名称'), 600),
        ('All text converted to outlines, do not change anything · 文字已转曲，请勿修改', 400),
        (f'Pages 2–{fin} of this PDF: print-ready file, {W + 6:g} × {H + 6:g} mm per page ({imp.get("format_court", "A5")} + 3 mm bleed) · '
         f'本PDF第2–{fin}页：印刷文件，每页{W + 6:g} × {H + 6:g} mm（含3mm出血）', 600),
    ]
    ny = y + 2
    lignes = ''.join(f'<div style="font-weight:{wt};margin-bottom:1.3mm">{t_}</div>' for t_, wt in notes)
    cart = f'<div class="abs" style="left:{x0}mm;top:{ny}mm;width:{larg}mm;box-sizing:border-box;border:0.2mm solid #111;padding:3mm 4mm 2mm;font-size:2.75mm">{lignes}</div>'
    css_cjk = K.cjk_css(''.join(t_ for t_, _ in notes) + titre_doc + consigne + ''.join(c for _, c in langues.values()) + '第版', tmp)
    polices = ''.join(f"@font-face{{font-family:'Poppins';font-weight:{wt};src:url('{u(os.path.join(K.A, 'polices', f'poppins-latin-{wt}-normal.woff2'))}') format('woff2');}}"
                      for wt in (400, 600))
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{polices}{css_cjk}'
            '@page { size:297mm 210mm; margin:0 } html,body { margin:0; padding:0; background:#fff }'
            f'body {{ font-family:{ANNO}; color:#111; line-height:1.35; -webkit-print-color-adjust:exact; print-color-adjust:exact }}'
            '.abs { position:absolute }</style></head><body>'
            f'<div style="position:relative;width:297mm;height:210mm;overflow:hidden">{titre}{"".join(blocs)}{cart}</div></body></html>'), ny


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dossier = os.path.abspath(sys.argv[1])
    brouillon = '--brouillon' in sys.argv
    marque = json.load(open(os.path.join(K.MOTEUR, 'marque.json'), encoding='utf-8'))
    produit = json.load(open(os.path.join(dossier, 'produit.json'), encoding='utf-8'))
    P = K.deep_merge({k: v for k, v in marque.items() if not k.startswith('_')}, produit)
    source = sys.argv[sys.argv.index('--source') + 1] if '--source' in sys.argv else 'guide'
    contenu = json.load(open(os.path.join(dossier, source, 'contenu.json'), encoding='utf-8'))
    configurer(contenu)
    modele = re.sub(r'[^A-Za-z0-9_-]', '', P['modele'])
    prefixe = contenu.get('fichier', 'guide')
    tmp = os.path.join(tempfile.gettempdir(), f'guide_{modele}' + ('' if source == 'guide' else f'_{source}'))
    os.makedirs(tmp, exist_ok=True)
    out = os.path.join(dossier, source)
    n_conf = len(re.findall(r'\{\{.*?\}\}', json.dumps([contenu[lg] for lg in contenu['langues']], ensure_ascii=False)))
    pages_total = sum(len(contenu[lg]) for lg in contenu['langues'])

    def rendre(b, nom):
        corps = ''.join(html_langue(contenu[lg], {'P': P, 'dossier': dossier, 'langue': lg}, b) for lg in contenu['langues'])
        html = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css(b, contenu.get("css", ""))}</style></head><body>{corps}</body></html>'
        open(os.path.join(tmp, f'{nom}.html'), 'w', encoding='utf-8').write(html)
        K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, f'{nom}.html'), os.path.join(tmp, nom), str(W + 2 * b), str(H + 2 * b), '1'])
        return json.load(open(os.path.join(tmp, f'{nom}.controle.json'), encoding='utf-8'))

    print(f'› Guide {P["modele"]} ({pages_total} pages, {W:g} × {H:g} mm)…')
    warn = rendre(0, 'numerique')
    pdf_num = os.path.join(out, f'{modele}_{prefixe}_installation_FR_EN.pdf')
    K.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.6', '-dPDFSETTINGS=/printer',
           f'-sOutputFile={pdf_num}', os.path.join(tmp, 'numerique.pdf')])
    # aperçus : planche de toutes les pages
    apercu = os.path.join(tmp, 'apercu')
    for f in os.listdir(tmp):
        if f.startswith('apercu-'):
            os.remove(os.path.join(tmp, f))
    K.run(['pdftoppm', '-r', '60', '-png', pdf_num, apercu])
    imgs = sorted(f for f in os.listdir(tmp) if f.startswith('apercu-'))
    ims = [Image.open(os.path.join(tmp, f)).convert('RGB') for f in imgs]
    if ims:
        cw, ch = ims[0].size
        cols = 6 if len(ims) > 8 else 4
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * (cw + 16) + 16, rows * (ch + 16) + 16), (205, 210, 218))
        for i, im in enumerate(ims):
            sheet.paste(im, (16 + (i % cols) * (cw + 16), 16 + (i // cols) * (ch + 16)))
        sheet.save(os.path.join(out, f'{modele}_{prefixe}_apercu.png'), optimize=True)

    if not brouillon:
        pdf_imp = os.path.join(out, f'{modele}_{prefixe}_impression_CMJN.pdf')
        if n_conf:
            print(f'⛔ PDF d’impression NON généré : {n_conf} information(s) encore « à confirmer » (en orange).')
            for f in (pdf_imp, os.path.join(out, f'{modele}_{prefixe}_dossier_fournisseur.pdf')):
                if os.path.exists(f):
                    os.remove(f)
        else:
            print('› Version impression (fond perdu 3 mm, CMJN)…')
            rendre(3, 'impression')
            src = gris_en_noir(os.path.join(tmp, 'impression.pdf'), os.path.join(tmp, 'impression_gris.pdf'))
            K.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-sColorConversionStrategy=CMYK',
                   '-sProcessColorModel=DeviceCMYK', '-dCompatibilityLevel=1.6', '-dNoOutputFonts', *SANS_PERTE,
                   f'-sOutputFile={pdf_imp}', src])
            print('› Dossier fournisseur (fiche d’impression anglais / chinois + fichier d’impression)…')
            for f in os.listdir(tmp):
                if f.startswith('vignette-'):
                    os.remove(os.path.join(tmp, f))
            K.run(['pdftoppm', '-r', '110', '-png', pdf_num, os.path.join(tmp, 'vignette')])
            vignettes = sorted(os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith('vignette-'))
            P['_date_en'] = datetime.date.today().strftime('%d %b %Y')
            html, _ = bat(P, contenu, tmp, vignettes)
            open(os.path.join(tmp, 'bat.html'), 'w', encoding='utf-8').write(html)
            K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, 'bat.html'), os.path.join(tmp, 'bat'), '297', '210', '1.5'])
            K.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-sColorConversionStrategy=CMYK',
                   '-sProcessColorModel=DeviceCMYK', '-dCompatibilityLevel=1.6', '-dNoOutputFonts', *SANS_PERTE,
                   f'-sOutputFile={os.path.join(out, f"{modele}_{prefixe}_dossier_fournisseur.pdf")}', os.path.join(tmp, 'bat.pdf'), pdf_imp])

    print(f'\nAperçu : {out}/{modele}_{prefixe}_apercu.png')
    if n_conf:
        print(f'ℹ {n_conf} information(s) à confirmer, affichées en orange.')
    if warn:
        print(f'⚠ {len(warn)} alerte(s) de mise en page :')
        for x in warn:
            print(f'  - [{x["face"]}] {x["type"]} : {x["element"]}')
    else:
        print('✓ Aucun débordement ni chevauchement détecté.')


if __name__ == '__main__':
    main()
