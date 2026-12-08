#!/usr/bin/env python3
"""Étiquette produit standard Daewoo (emballage, stock, logistique) : logo, titre, SKU et code-barres EAN-13.

Usage :
  python3 etiquette_ean.py <dossier_produit>              → aperçu + fichier d'impression 1:1 + planche A4 + dossier fournisseur
  python3 etiquette_ean.py <dossier_produit> --brouillon  → aperçu et contrôles seulement

Lit « sku », « ean » et la clé « etiquette_ean » de <dossier_produit>/produit.json :
  titre : [français, anglais] ; sous_titre : ligne facultative (ex. « Pour caméra IF505 · For IF505 camera ») ;
  largeur, hauteur, rayon (mm, 70 × 37 mm par défaut : format courant des planches A4 de 24 étiquettes) ;
  ean_grossissement (0.85 par défaut, minimum GS1 : 0.80) ; position : [anglais, chinois] pour le BAT ;
  planche : {colonnes, lignes, marge_haut, marge_gauche} pour l'impression au bureau (3 × 8 sans marge latérale par défaut).
Livrables écrits dans <dossier_produit>/etiquette/. Noir en noir seul (K), logo en rouge Daewoo.
"""
import datetime, json, os, re, sys, tempfile
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construire as K  # noqa: E402
import etiquette as ET  # noqa: E402

NOIR, GRIS = '#000000', '#4D4D4D'
MAG = '#EC008C'
ANNO = ET.ANNO
DEFAUT = {'largeur': 70, 'hauteur': 37, 'rayon': 0, 'marge': 2.6, 'marge_controle': 1.5, 'ean_grossissement': 0.85,
          'ean_hauteur': 1.0, 'logo': 15,
          'position': ['on each package, on a flat area (not over a fold or a seal)', '贴在每个包装的平整处（不要跨折痕或封口）'],
          'matiere_en': 'white self-adhesive label (coated paper or PP), permanent adhesive',
          'matiere_cn': '白色不干胶标签（铜版纸或PP），永久性背胶',
          'planche': {'colonnes': 3, 'lignes': 8, 'marge_haut': 0.5, 'marge_gauche': 0}}


def contenu(P, E):
    """HTML de l'étiquette (repère : coin haut gauche, en mm)."""
    W, H, M = E['largeur'], E['hauteur'], E['marge']
    esvg, ew, eh = K.ean_svg(P['ean'], E['ean_grossissement'], E['ean_hauteur'])
    titre = E['titre']
    sous = ET.T(E['sous_titre'], 1.75, 400, NOIR, 1.25, 'margin-top:0.8mm', nom='sous-titre') if E.get('sous_titre') else ''
    return f'''
<div style="position:absolute;left:{M}mm;top:{M}mm;width:{W - 2 * M}mm;height:{H - 2 * M}mm;display:flex;gap:2mm">
  <div style="flex:1;min-width:0;display:flex;flex-direction:column">
    {K.logo(E['logo'], P['couleurs']['rouge'])}
    <div style="height:0.2mm;background:{NOIR};margin:1.4mm 0 1.3mm"></div>
    {ET.T(titre[0], 2.5, 600, NOIR, 1.16, nom='titre FR')}
    {ET.T(titre[1], 1.85, 400, GRIS, 1.2, 'margin-top:0.5mm', nom='titre EN') if len(titre) > 1 else ''}
    {sous}
    <div style="flex:1"></div>
    <div class="chk" data-nom="SKU" style="display:flex;align-items:baseline;gap:1.1mm;white-space:nowrap">
      <span style="font-size:1.75mm;font-weight:500;color:{GRIS};letter-spacing:0.08em">SKU</span>
      <span style="font-size:3.3mm;font-weight:700;color:{NOIR};letter-spacing:0.02em">{P['sku']}</span></div>
  </div>
  <div class="chk" data-nom="EAN" style="flex:none;align-self:center">{esvg}</div>
</div>'''


def face(P, E, bord=False):
    W, H, R = E['largeur'], E['hauteur'], E['rayon']
    trait = (f'<svg style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;overflow:visible" viewBox="0 0 {W} {H}">'
             f'<rect x="0" y="0" width="{W}" height="{H}" rx="{R}" fill="none" stroke="{MAG}" stroke-width="{bord}"/></svg>') if bord else ''
    return f'<div style="position:absolute;inset:0;background:#fff;border-radius:{R}mm"></div>{contenu(P, E)}{trait}'


def bat(P, E, tmp):
    """Planche A4 paysage : étiquette agrandie et cotée, taille réelle, consignes anglais / chinois."""
    W, H, R = E['largeur'], E['hauteur'], E['rayon']
    k = int(min(2.5, 150 / W, 90 / H) * 4) / 4   # agrandissement arrondi au quart (200 %, 225 %…)
    x0, y0 = 22, 36
    big = (f'<div style="position:absolute;left:{x0}mm;top:{y0}mm;width:{W}mm;height:{H}mm;transform:scale({k});transform-origin:0 0">'
           f'{face(P, E, 0.35 / k)}</div>')
    sx, sy = x0 + W * k + 16, y0
    small = f'<div style="position:absolute;left:{sx}mm;top:{sy}mm;width:{W}mm;height:{H}mm">{face(P, E, 0.2)}</div>'
    bw, bh = W * k, H * k
    coins = f', corner radius {R:g} mm · 圆角{R:g}mm' if R else ', square corners · 直角'
    notes = [
        (f'Size · 尺寸：{W:g} × {H:g} mm{coins}', 400, '#111'),
        (f'Material · 材质：{E["matiere_cn"]} ({E["matiere_en"]})', 400, '#111'),
        ('Colours · 颜色：black K only + DAEWOO red C0 M88 Y88 K9 (logo) · 黑色单K + 红色（标志）', 400, '#111'),
        ('White = no ink (label stock) · 白色 = 不印刷（标签底色）', 400, '#111'),
        ('Magenta line = die-cut, do not print · 品红线 = 模切线（不印刷）', 400, MAG),
        (f'Barcode EAN-13 {P["ean"]}: do not resize or change, it must scan · 条形码EAN-13：请勿缩放或修改，必须可扫描', 600, '#111'),
        (f'Position: {E["position"][0]} · 位置：{E["position"][1]}', 600, '#111'),
        ('Page 2: print-ready file, actual size · 第2页：印刷文件（1:1）', 600, '#111'),
        ('All text converted to outlines · 文字已转曲', 400, '#111'),
    ]
    nx, ny = x0 - 7, y0 + bh + 12
    yy = ny + 5.5
    txt = []
    for line, wgt, col in notes:
        txt.append(f'<text x="{nx + 4}" y="{yy:.2f}" font-family="{ANNO}" font-weight="{wgt}" font-size="2.7" fill="{col}">{line}</text>')
        yy += 2.7 * 1.62
    svg = (f'<svg style="position:absolute;left:0;top:0;width:297mm;height:210mm" viewBox="0 0 297 210">'
           f'<g stroke="#111" stroke-width="0.2" fill="none">'
           f'<line x1="{x0}" y1="{y0 - 5}" x2="{x0 + bw}" y2="{y0 - 5}"/><line x1="{x0}" y1="{y0 - 7}" x2="{x0}" y2="{y0 - 3}"/>'
           f'<line x1="{x0 + bw}" y1="{y0 - 7}" x2="{x0 + bw}" y2="{y0 - 3}"/>'
           f'<line x1="{x0 - 5}" y1="{y0}" x2="{x0 - 5}" y2="{y0 + bh}"/><line x1="{x0 - 7}" y1="{y0}" x2="{x0 - 3}" y2="{y0}"/>'
           f'<line x1="{x0 - 7}" y1="{y0 + bh}" x2="{x0 - 3}" y2="{y0 + bh}"/></g>'
           f'<text x="{x0 + bw / 2}" y="{y0 - 6.2}" text-anchor="middle" font-family="{ANNO}" font-size="3" fill="#111">{W:g} mm</text>'
           f'<text x="{x0 - 6.2}" y="{y0 + bh / 2}" text-anchor="middle" font-family="{ANNO}" font-size="3" fill="#111" '
           f'transform="rotate(-90 {x0 - 6.2} {y0 + bh / 2})">{H:g} mm</text>'
           f'<text x="{x0}" y="{y0 + bh + 6}" font-family="{ANNO}" font-size="3" font-weight="600" fill="#111">Enlarged {k * 100:g} % · 放大{k * 100:g}%</text>'
           f'<text x="{sx}" y="{sy + H + 5}" font-family="{ANNO}" font-size="3" font-weight="600" fill="#111">Actual size 100 % · 实际尺寸</text>'
           f'<text x="{x0 - 7}" y="13" font-family="{ANNO}" font-size="5" font-weight="600" fill="#111">DAEWOO {P["sku"]} — PACKAGE LABEL · 包装标签</text>'
           f'<text x="{x0 - 7}" y="19.5" font-family="{ANNO}" font-size="2.9" fill="#555">Version {E.get("version", "1")} — {P["_date_en"]} · '
           f'第{E.get("version", "1")}版 · Label to stick on each package · 贴在每个包装上的标签</text>'
           f'<rect x="{nx}" y="{ny}" width="{297 - 2 * nx}" height="{yy - ny - 1}" fill="none" stroke="#111" stroke-width="0.2"/>{"".join(txt)}</svg>')
    css = K.cjk_css(''.join(n[0] for n in notes) + '包装标签版贴在每个上的放大实际尺寸第', tmp)
    return ET.page(297, 210, big + small + svg, css)


def planche(P, E):
    """Planche A4 portrait pour l'impression au bureau (étiquettes adhésives prédécoupées)."""
    W, H, pl = E['largeur'], E['hauteur'], E['planche']
    cases = ''.join(f'<div style="position:absolute;left:{pl["marge_gauche"] + c * W}mm;top:{pl["marge_haut"] + r * H}mm;width:{W}mm;height:{H}mm">'
                    f'{contenu(P, E)}</div>' for r in range(pl['lignes']) for c in range(pl['colonnes']))
    return ET.page(210, 297, cases)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dossier = os.path.abspath(sys.argv[1])
    brouillon = '--brouillon' in sys.argv
    marque = json.load(open(os.path.join(K.MOTEUR, 'marque.json'), encoding='utf-8'))
    produit = json.load(open(os.path.join(dossier, 'produit.json'), encoding='utf-8'))
    P = K.deep_merge({k: v for k, v in marque.items() if not k.startswith('_')}, produit)
    P['_date_en'] = datetime.date.today().strftime('%d %b %Y')
    for k in ('sku', 'ean'):
        if not P.get(k):
            sys.exit(f'Champ obligatoire manquant dans produit.json : « {k} »')
    K.ean_modules(P['ean'])  # refuse un EAN dont la clé de contrôle est fausse
    if not (produit.get('etiquette_ean') or {}).get('titre'):
        sys.exit('Champ obligatoire manquant : « etiquette_ean.titre » ([français, anglais]).')
    E = K.deep_merge(DEFAUT, produit['etiquette_ean'])
    if E['ean_grossissement'] < 0.8:
        sys.exit('EAN-13 : grossissement minimum 0,80 (GS1).')
    sku = re.sub(r'[^A-Za-z0-9_-]', '', P['sku'])
    tmp = os.path.join(tempfile.gettempdir(), f'etiquette_ean_{sku}')
    os.makedirs(tmp, exist_ok=True)
    out = os.path.join(dossier, 'etiquette')
    os.makedirs(out, exist_ok=True)
    W, H = E['largeur'], E['hauteur']

    print(f'› Étiquette EAN {P["sku"]} ({W:g} × {H:g} mm)…')
    corps = (f'<div class="face" data-role="étiquette" data-marge="{E["marge_controle"]}" style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm">'
             f'{contenu(P, E)}</div>')
    open(os.path.join(tmp, 'impression.html'), 'w', encoding='utf-8').write(ET.page(W, H, corps))
    K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, 'impression.html'), os.path.join(tmp, 'impression'), str(W), str(H), '12'])
    warn = json.load(open(os.path.join(tmp, 'impression.controle.json'), encoding='utf-8'))
    Image.open(os.path.join(tmp, 'impression.png')).convert('RGB').save(os.path.join(out, f'{sku}_etiquette_ean_apercu.png'), optimize=True)

    if not brouillon:
        print('› BAT, fichier d’impression 1:1 et planche A4…')
        open(os.path.join(tmp, 'bat.html'), 'w', encoding='utf-8').write(bat(P, E, tmp))
        K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, 'bat.html'), os.path.join(tmp, 'bat'), '297', '210', '1.5'])
        open(os.path.join(tmp, 'planche.html'), 'w', encoding='utf-8').write(planche(P, E))
        K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, 'planche.html'), os.path.join(tmp, 'planche'), '210', '297', '1'])
        gs = ['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-sColorConversionStrategy=CMYK',
              '-sProcessColorModel=DeviceCMYK', '-dUseFastColor', '-dCompatibilityLevel=1.6', '-dAutoRotatePages=/None', '-dNoOutputFonts']
        noir_seul = ['-c', '{} setblackgeneration {} setundercolorremoval', '-f']
        K.run(gs + [f'-sOutputFile={out}/{sku}_etiquette_ean_dossier_fournisseur.pdf'] + noir_seul + [f'{tmp}/bat.pdf', f'{tmp}/impression.pdf'])
        K.run(gs + [f'-sOutputFile={out}/{sku}_etiquette_ean_impression_CMJN.pdf'] + noir_seul + [f'{tmp}/impression.pdf'])
        K.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.6', '-dAutoRotatePages=/None',
               '-dNoOutputFonts', f'-sOutputFile={out}/{sku}_etiquette_ean_planche_A4.pdf', f'{tmp}/planche.pdf'])
        encres = [float(v) for v in K.run(['gs', '-q', '-o', '-', '-sDEVICE=inkcov', f'{out}/{sku}_etiquette_ean_impression_CMJN.pdf']).split()[:4]]
        print('  couverture C M J N : ' + ' '.join(f'{v:.3f}' for v in encres))
        if encres[0] > 0.0005:
            warn.append({'type': 'du cyan apparaît dans le fichier d’impression (noir quadri ?)', 'element': '-'})

    print(f'\nAperçu : {out}/{sku}_etiquette_ean_apercu.png')
    if warn:
        print(f'⚠ {len(warn)} alerte(s) de mise en page :')
        for x in warn:
            print(f'  - {x["type"]} : {x["element"]}')
    else:
        print('✓ Aucun débordement ni chevauchement détecté.')


if __name__ == '__main__':
    main()
