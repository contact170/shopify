#!/usr/bin/env python3
"""Étiquette signalétique Daewoo à coller sur l'appareil (modèle, alimentation, lot, n° de série, importateur, CE, DEEE, QR).
Petite étiquette : « qr »: 0 retire le QR code, « qr_position »: "bas" le place seul en bas à droite (sans légende, origine
sur deux lignes), « avertissement »: [] retire l'avertissement, « position »: [anglais, chinois] précise l'emplacement sur le BAT. Les informations à confirmer s'écrivent entre {{…}} : elles bloquent les fichiers fournisseur.

Usage :
  python3 etiquette.py <dossier_produit>              → dossier fournisseur + fichier d'impression + aperçu
  python3 etiquette.py <dossier_produit> --brouillon  → aperçu et contrôles seulement

Lit la clé « etiquette » de <dossier_produit>/produit.json ; les valeurs par défaut (taille, avertissement,
origine, matière…) viennent de la clé « etiquette » de marque.json. Livrables écrits dans <dossier_produit>/etiquette/.
Le blanc de l'étiquette n'est pas imprimé ; le noir et les gris sortent en noir seul (K) et le rouge Daewoo en C0 M88 Y88 K9.
"""
import datetime, json, os, re, sys, tempfile
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construire as K  # noqa: E402

NOIR, GRIS, GRIS_CLAIR = '#000000', '#4D4D4D', '#808080'
MAG = '#EC008C'
ANNO = "Poppins, 'Noto Sans SC', sans-serif"


def qr_simple(url, size):
    """QR noir sans pastille centrale (impression une couleur, petite taille)."""
    import segno
    q = segno.make(url, error='m', micro=False)
    m = [list(r) for r in q.matrix]
    n = len(m)
    d = []
    for y, row in enumerate(m):
        x = 0
        while x < n:
            if row[x]:
                s0 = x
                while x < n and row[x]:
                    x += 1
                d.append(f'M{s0} {y}h{x - s0}v1h-{x - s0}z')
            else:
                x += 1
    return (f'<svg class="chk" data-nom="QR code" viewBox="0 0 {n} {n}" shape-rendering="crispEdges" '
            f'style="width:{size:.3f}mm;height:{size:.3f}mm;display:block"><path d="{"".join(d)}" fill="{NOIR}"/></svg>'), n


def T(text, size, weight=400, color=NOIR, lh=1.22, extra='', nom=None):
    return K.T(text, size, weight, color, 0, lh, extra, True, nom)


def ligne_html(i, lab, val, opt, E, bat):
    """Ligne « libellé : valeur ». Valeur vide + "variable" → plage blanche laissée à l'usine (contour magenta sur le BAT)."""
    tete = f'<span style="color:{GRIS}">{K.typo(lab)}&nbsp;:</span>'
    st = f'font-size:{E["corps"]:.3f}mm;line-height:1.32;white-space:nowrap'
    if opt and opt[0] == 'variable' and not val:
        cadre = f'outline:0.12mm dashed {MAG};outline-offset:0.1mm;' if bat else ''
        return (f'<div class="chk" data-nom="ligne {i + 1}" style="{st};display:flex;align-items:stretch">{tete}'
                f'<span style="flex:1;min-width:12mm;margin-left:0.9mm;{cadre}"></span></div>')
    return f'<div class="chk" data-nom="ligne {i + 1}" style="{st}">{tete} <span style="font-weight:600">{K.typo(val)}</span></div>'


def contenu(P, E, bat=False):
    """HTML de l'étiquette (repère : coin haut gauche, en mm)."""
    m = P['_marque']
    W, H, M = E['largeur'], E['hauteur'], E['marge_texte']
    bloc_qr = qr_bas = ''
    if E.get('qr') and E.get('qr_position') == 'bas':  # petite étiquette : QR seul, en bas à droite
        qr_bas = qr_simple(m['application']['qr_url'], E['qr'])[0]
    elif E.get('qr'):  # qr = 0 : pas de QR code
        qr, n = qr_simple(m['application']['qr_url'], E['qr'])
        bloc_qr = (f'<div style="display:flex;flex-direction:column;align-items:center;flex:none">{qr}'
                   + T(E['qr_legende'][0], E['petit'], 500, NOIR, 1.15, 'margin-top:0.35mm;text-align:center;white-space:nowrap', nom='légende QR FR')
                   + T(E['qr_legende'][1], E['petit'], 400, GRIS, 1.15, 'text-align:center;white-space:nowrap', nom='légende QR EN') + '</div>')
    lignes = ''.join(ligne_html(i, lab, val, opt, E, bat) for i, (lab, val, *opt) in enumerate(E['lignes']))
    imp = m['importateur']
    importateur = (f'<b style="font-weight:600">Importateur · Importer&nbsp;:</b> {imp[0]}, {", ".join(imp[1:-2])}, {imp[-2]} – {imp[-1]}')
    logos = ''.join(K.trace_svg(nm, hg, NOIR)[0] for nm, hg in E['logos'])
    av = E.get('avertissement') or []
    avert = ''.join(T(a, E['petit'], 400, NOIR if i == 0 else GRIS, 1.22, nom=f'avertissement {i + 1}') for i, a in enumerate(av))
    origine = E['origine'].replace(' · ', '<br>') if qr_bas else E['origine']
    bas = f'''{T(importateur, E['petit'] * 1.05, 400, NOIR, 1.25, nom='importateur')}
  <div style="flex:1"></div>
  <div style="display:flex;align-items:flex-end;gap:1.8mm">
    <div class="chk" data-nom="logos réglementaires" style="display:flex;gap:1.3mm;align-items:flex-end;flex:none">{logos}</div>
    <div style="display:flex;flex-direction:column;min-width:0">
      {avert}
      {T(origine, E['petit'] * 1.12, 600, NOIR, 1.2, 'margin-top:0.35mm' if av else '', nom='origine')}
    </div>
  </div>'''
    if qr_bas:  # importateur et logos à gauche, QR dans sa propre colonne (zone blanche d'au moins 4 modules autour)
        bas = (f'<div style="flex:1 0 auto;display:flex;gap:1.2mm"><div style="flex:1;min-width:0;display:flex;flex-direction:column">{bas}</div>'
               f'<div style="flex:none;align-self:flex-end">{qr_bas}</div></div>')
    return f'''
<div class="etq" style="position:absolute;left:{M}mm;top:{M}mm;width:{W - 2 * M}mm;height:{H - 2 * M}mm;display:flex;flex-direction:column">
  <div style="display:flex;justify-content:space-between;align-items:center">
    {K.logo(E['logo'], P['couleurs']['rouge'])}
    {T(P['modele'], E['corps'] * 1.75, 700, NOIR, 1, nom='modèle (en-tête)')}
  </div>
  <div style="height:0.22mm;background:{NOIR};margin:1.0mm 0 1.0mm"></div>
  <div style="display:flex;justify-content:space-between;gap:1.6mm">
    <div style="display:flex;flex-direction:column;gap:0.15mm;min-width:0;flex:1">
      {T(E['designation'][0], E['corps'] * 1.2, 600, NOIR, 1.2, nom='désignation FR')}
      {T(E['designation'][1], E['corps'] * 0.92, 400, GRIS, 1.2, 'margin-bottom:0.75mm', nom='désignation EN')}
      {lignes}
    </div>
    {bloc_qr}
  </div>
  <div style="height:0.12mm;background:{NOIR};margin:1.0mm 0 0.9mm"></div>
  {bas}
</div>'''


def polices():
    return ''.join(f"@font-face{{font-family:'Poppins';font-weight:{wt};src:url('{K.uri(os.path.join(K.A, 'polices', f'poppins-latin-{wt}-normal.woff2'))}') format('woff2');}}"
                   for wt in (300, 400, 500, 600, 700))


def page(W, H, corps, extra_css=''):
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{polices()}{extra_css}
@page {{ size:{W}mm {H}mm; margin:0 }}
html,body {{ margin:0; padding:0; background:#fff }}
body {{ font-family:'Poppins',sans-serif; color:#000; -webkit-print-color-adjust:exact; print-color-adjust:exact; text-rendering:geometricPrecision }}
.abs {{ position:absolute }}
.etq > * {{ flex-shrink:0 }}
</style></head><body><div style="position:relative;width:{W}mm;height:{H}mm;overflow:hidden;background:#fff">{corps}</div></body></html>'''


def bat(P, E, tmp):
    """Planche A4 paysage : titre, étiquette agrandie et cotée, taille réelle, cartouche anglais / chinois pleine largeur."""
    W, H, R = E['largeur'], E['hauteur'], E['rayon']
    k = min(2.5, 150 / W, 90 / H)
    x0, y0 = 22, 36
    inner = contenu(P, E, bat=True)
    big = (f'<div style="position:absolute;left:{x0}mm;top:{y0}mm;width:{W}mm;height:{H}mm;transform:scale({k});transform-origin:0 0">'
           f'<div style="position:absolute;inset:0;background:#fff;border-radius:{R}mm"></div>{inner}'
           f'<svg style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;overflow:visible" viewBox="0 0 {W} {H}">'
           f'<rect x="0" y="0" width="{W}" height="{H}" rx="{R}" fill="none" stroke="{MAG}" stroke-width="{0.35 / k}"/></svg></div>')
    sx, sy = x0 + W * k + 16, y0
    small = (f'<div style="position:absolute;left:{sx}mm;top:{sy}mm;width:{W}mm;height:{H}mm">{inner}'
             f'<svg style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;overflow:visible" viewBox="0 0 {W} {H}">'
             f'<rect x="0" y="0" width="{W}" height="{H}" rx="{R}" fill="none" stroke="{MAG}" stroke-width="0.2"/></svg></div>')
    # cotes
    bw, bh = W * k, H * k
    cotes = (f'<svg style="position:absolute;left:0;top:0;width:297mm;height:210mm" viewBox="0 0 297 210">'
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
             f'<text x="{x0 - 7}" y="13" font-family="{ANNO}" font-size="5" font-weight="600" fill="#111">DAEWOO {P["modele"]} — PRODUCT LABEL · 产品标签</text>'
             f'<text x="{x0 - 7}" y="19.5" font-family="{ANNO}" font-size="2.9" fill="#555">Version {E["version"]} — {P["_date_en"]} · 第{E["version"]}版 · '
             f'Label to stick on the product · 贴在产品上的标签</text></svg>')
    fab = E
    notes = [
        (f'Size · 尺寸：{W:g} × {H:g} mm, corner radius {R:g} mm · 圆角{R:g}mm', 400, 2.7, '#111'),
        (f'Material · 材质：{fab["matiere_cn"]} ({fab["matiere_en"]})', 400, 2.7, '#111'),
        ('Colours · 颜色：black K only + DAEWOO red C0 M88 Y88 K9 (logo) · 黑色单K + 红色（标志）', 400, 2.7, '#111'),
        ('White = no ink (label stock) · 白色 = 不印刷（标签底色）', 400, 2.7, '#111'),
        ('Magenta line = die-cut, do not print · 品红线 = 模切线（不印刷）', 400, 2.7, MAG), ('', 400, 1.5, '#111'),
    ]
    for lab, val, *opt in E['lignes']:
        if opt and opt[0] == 'variable':
            # consignes propres à la ligne (anglais, chinois) ; à défaut, date de fabrication au format donné
            en = opt[1] if len(opt) > 1 else f'production date printed by the factory for each batch, format {val}'
            cn = opt[2] if len(opt) > 2 else f'生产日期由工厂按批次打印，格式 {val}'
            notes.append((f'Variable data: {en}', 600, 2.7, '#D4380D'))
            notes.append((f'可变数据：{cn}', 600, 2.7, '#D4380D'))
    notes += [
        *([('QR code: Daewoo Home Connect app download, do not change · 二维码：App下载链接，请勿更改', 400, 2.7, '#111')] if E.get('qr') else []),
        ('Replaces your current label: no other logo (no China RoHS “10” logo) · 替换原标签：不要添加其他标志（不要“10”环保标志）', 400, 2.7, '#111'),
        (f'Position: {E.get("position", ["on the camera body, same place as the current label", "与原标签相同位置"])[0]} · '
         f'位置：{E.get("position", ["", "与原标签相同位置"])[1]}', 400, 2.7, '#111'),
        ('Page 2: print-ready file, actual size · 第2页：印刷文件（1:1）', 600, 2.7, '#111'),
        ('All text converted to outlines · 文字已转曲', 400, 2.7, '#111'),
    ]
    for r_ in E.get('remarques', []):
        notes.append((r_, 600, 2.7, '#D4380D'))
    nx, ny = x0 - 7, y0 + bh + 12
    yy = ny + 5.5
    txt = []
    for line, wgt, fs, col in notes:
        if line:
            txt.append(f'<text x="{nx + 4}" y="{yy:.2f}" font-family="{ANNO}" font-weight="{wgt}" font-size="{fs}" fill="{col}">{line}</text>')
        yy += fs * 1.62
    cart = (f'<svg style="position:absolute;left:0;top:0;width:297mm;height:210mm" viewBox="0 0 297 210">'
            f'<rect x="{nx}" y="{ny}" width="{297 - 2 * nx}" height="{yy - ny - 1}" fill="none" stroke="#111" stroke-width="0.2"/>{"".join(txt)}</svg>')
    if yy > 205:
        print(f'  ⚠ cartouche du BAT trop long ({yy:.0f} mm > 205 mm)')
    css = K.cjk_css(''.join(n[0] for n in notes) + '产品标签版贴在上的放大实际尺寸', tmp)
    return page(297, 210, big + small + cotes + cart, css), ''.join(txt)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dossier = os.path.abspath(sys.argv[1])
    brouillon = '--brouillon' in sys.argv
    marque = json.load(open(os.path.join(K.MOTEUR, 'marque.json'), encoding='utf-8'))
    produit = json.load(open(os.path.join(dossier, 'produit.json'), encoding='utf-8'))
    P = K.deep_merge({k: v for k, v in marque.items() if not k.startswith('_')}, produit)
    P['_marque'] = P
    P['_date_en'] = datetime.date.today().strftime('%d %b %Y')
    if 'etiquette' not in produit:
        sys.exit('Clé « etiquette » absente de produit.json (voir packaging/EF503/produit.json).')
    E = P['etiquette']
    for k in ('designation', 'lignes'):
        if not E.get(k):
            sys.exit(f'Étiquette : champ obligatoire manquant « etiquette.{k} »')
    E['logos'] = [tuple(x) for x in E['logos']]
    modele = re.sub(r'[^A-Za-z0-9_-]', '', P['modele'])
    tmp = os.path.join(tempfile.gettempdir(), f'etiquette_{modele}')
    os.makedirs(tmp, exist_ok=True)
    out = os.path.join(dossier, 'etiquette')
    os.makedirs(out, exist_ok=True)
    W, H = E['largeur'], E['hauteur']

    print(f'› Étiquette {P["modele"]} ({W:g} × {H:g} mm)…')
    corps = f'<div class="face" data-role="étiquette" data-marge="{E["marge_controle"]}" style="position:absolute;left:0;top:0;width:{W}mm;height:{H}mm">{contenu(P, E)}</div>'
    open(os.path.join(tmp, 'impression.html'), 'w', encoding='utf-8').write(page(W, H, corps))
    K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, 'impression.html'), os.path.join(tmp, 'impression'), str(W), str(H), '12'])
    warn = json.load(open(os.path.join(tmp, 'impression.controle.json'), encoding='utf-8'))
    for line in K.run(['pdffonts', os.path.join(tmp, 'impression.pdf')]).splitlines()[2:]:
        name = line.split()[0].split('+')[-1]
        if not name.startswith('Poppins'):
            warn.append({'face': '-', 'type': f'police de secours utilisée ({name})', 'element': '-'})
    Image.open(os.path.join(tmp, 'impression.png')).convert('RGB').save(os.path.join(out, f'{modele}_etiquette_apercu.png'), optimize=True)

    n_conf = len(re.findall(r'\{\{.*?\}\}', json.dumps(E, ensure_ascii=False)))
    if n_conf and not brouillon:
        print(f'⛔ {n_conf} information(s) à confirmer (en orange) : dossier fournisseur et fichier d’impression NON générés.')
        for f in (f'{modele}_etiquette_dossier_fournisseur.pdf', f'{modele}_etiquette_impression_CMJN.pdf'):
            if os.path.exists(os.path.join(out, f)):
                os.remove(os.path.join(out, f))
        brouillon = True
    if not brouillon:
        print('› Planche BAT et fichiers fournisseur…')
        html, _ = bat(P, E, tmp)
        open(os.path.join(tmp, 'bat.html'), 'w', encoding='utf-8').write(html)
        K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', os.path.join(tmp, 'bat.html'), os.path.join(tmp, 'bat'), '297', '210', '1.5'])
        # conversion simple avec génération du noir à 100 % : noir et gris neutres → noir seul (K),
        # jamais de noir quadri sur les petits textes (repérage)
        gs = ['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-sColorConversionStrategy=CMYK',
              '-sProcessColorModel=DeviceCMYK', '-dUseFastColor', '-dCompatibilityLevel=1.6', '-dAutoRotatePages=/None', '-dNoOutputFonts']
        noir_seul = ['-c', '{} setblackgeneration {} setundercolorremoval', '-f']
        K.run(gs + [f'-sOutputFile={out}/{modele}_etiquette_dossier_fournisseur.pdf'] + noir_seul + [f'{tmp}/bat.pdf', f'{tmp}/impression.pdf'])
        K.run(gs + [f'-sOutputFile={out}/{modele}_etiquette_impression_CMJN.pdf'] + noir_seul + [f'{tmp}/impression.pdf'])
        encres = [float(v) for v in K.run(['gs', '-q', '-o', '-', '-sDEVICE=inkcov', f'{out}/{modele}_etiquette_impression_CMJN.pdf']).split()[:4]]
        print('  couverture C M J N : ' + ' '.join(f'{v:.3f}' for v in encres))
        if encres[0] > 0.0005:
            warn.append({'face': '-', 'type': 'du cyan apparaît dans le fichier d’impression (noir quadri ?)', 'element': '-'})

    print(f'\nAperçu : {out}/{modele}_etiquette_apercu.png')
    if warn:
        print(f'⚠ {len(warn)} alerte(s) de mise en page :')
        for x in warn:
            print(f'  - {x["type"]} : {x["element"]}')
    else:
        print('✓ Aucun débordement ni chevauchement détecté.')
    if not brouillon:
        print(f'Livrables écrits dans {out}')
    elif n_conf:
        print(f'ℹ {n_conf} information(s) à confirmer, affichées en orange.')


if __name__ == '__main__':
    main()
