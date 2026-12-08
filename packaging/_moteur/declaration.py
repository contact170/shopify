#!/usr/bin/env python3
"""Déclaration UE de conformité (RED 2014/53/UE, annexe VI) d'un produit Daewoo, en français et en anglais (A4).

Usage :
  python3 declaration.py <dossier_produit>

Le contenu est dans <dossier_produit>/conformite/declaration.json : pour chaque langue, un titre, les rubriques
numérotées de l'annexe VI ([titre, texte HTML]) et le bloc de signature. Les informations à confirmer s'écrivent
entre {{…}} : elles s'affichent en orange et la déclaration porte alors la mention « PROJET », à ne pas signer.
Livrables écrits dans <dossier_produit>/conformite/ : <MODELE>_declaration_UE_conformite.pdf et un aperçu PNG.
"""
import json, os, re, sys, tempfile
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construire as K  # noqa: E402
from guide import NAVY, BLEU, TXT, GA  # noqa: E402

W, H = 210, 297
MX, MT = 18, 15


def t(s):
    return K.typo(s)


def page(L, D, dossier, projet):
    marque = json.load(open(os.path.join(K.MOTEUR, 'marque.json'), encoding='utf-8'))
    imp = marque['importateur']
    photo = os.path.join(dossier, D['photo'])
    rubriques = []
    for i, (titre, texte) in enumerate(L['rubriques']):
        img = (f'<img src="{K.uri(photo)}" style="height:{D.get("photo_hauteur", 30)}mm;flex:none;margin:-1mm 0 0 4mm">'
               if i == D.get('photo_rubrique', 0) else '')
        rubriques.append(f'<div class="rub chk" data-nom="rubrique {i + 1}"><div class="num">{i + 1}.</div>'
                         f'<div class="tit">{t(titre)}</div><div class="txt" style="display:flex"><div style="flex:1">{t(texte)}</div>{img}</div></div>')
    sig = L['signature']
    filigrane = (f'<div class="filigrane">{t(L.get("projet", "PROJET"))}</div>' if projet else '')
    return f'''<section class="page face" data-role="{L["code"]}" data-marge="8">{filigrane}
<div class="tete chk" data-nom="en-tête">
  <div>{K.logo(42, NAVY)}</div>
  <div class="coord">{t(imp[0].upper())}<br>{t(", ".join(imp[1:5]))}<br>{t(imp[5])}</div>
</div>
<div class="titre chk" data-nom="titre">
  <div><h1>{t(L["titre"])}</h1><div class="st">{t(L["sous_titre"])}</div>
  <div class="ref">{t(L["reference"])} : {t(D["reference"])}</div></div>
  {K.trace_svg("ce", 11, NAVY)[0]}
</div>
{"".join(rubriques)}
<div class="sig chk" data-nom="signature">
  <div><b>{t(sig[0])}</b><br>{t(sig[1])}<br>{t(sig[2])}</div>
  <img src="{K.uri(os.path.join(GA, "signature.png"))}" style="height:20mm">
</div>
<div class="pied chk" data-nom="pied">{t(D["reference"])} · {t(L["pied"])}</div>
</section>'''


def css(taille=2.75):
    """taille : corps du texte en mm (clé « taille » de declaration.json, pour une déclaration longue)."""
    polices = ''.join(f"@font-face{{font-family:'Poppins';font-weight:{wt};src:url('{K.uri(os.path.join(K.A, 'polices', f'poppins-latin-{wt}-normal.woff2'))}') format('woff2');}}"
                      for wt in (400, 500, 600, 700))
    return f'''{polices}
@page {{ size:{W}mm {H}mm; margin:0 }}
html,body {{ margin:0; padding:0; background:#fff }}
body {{ font-family:'Poppins',sans-serif; color:{TXT}; font-size:{taille}mm; line-height:1.42; -webkit-print-color-adjust:exact; print-color-adjust:exact }}
.page {{ position:relative; width:{W}mm; height:{H}mm; overflow:hidden; break-after:page; box-sizing:border-box; padding:{MT}mm {MX}mm 12mm;
        display:flex; flex-direction:column }}
.tete {{ display:flex; justify-content:space-between; align-items:center; padding-bottom:3mm; border-bottom:0.35mm solid {NAVY} }}
.coord {{ text-align:right; font-size:2.35mm; line-height:1.45; color:#444 }}
.titre {{ display:flex; justify-content:space-between; align-items:center; margin:6mm 0 4mm }}
h1 {{ margin:0; font-size:6.2mm; line-height:1.15; color:{NAVY}; font-weight:700; text-transform:uppercase; letter-spacing:0.01em }}
.st {{ font-size:2.9mm; color:{BLEU}; font-weight:500; margin-top:1mm }}
.ref {{ font-size:2.4mm; color:#666; margin-top:1mm }}
.rub {{ display:grid; grid-template-columns:6mm 46mm 1fr; column-gap:2mm; padding:1.8mm 0; border-top:0.2mm solid #D5DCE8 }}
.num {{ font-weight:700; color:{BLEU} }}
.tit {{ font-weight:600; color:{NAVY} }}
.txt ul {{ margin:0.5mm 0 0; padding-left:4mm }}
.txt li {{ margin-bottom:0.4mm }}
.petit {{ font-size:2.35mm; color:#555 }}
.sig {{ margin-top:auto; display:flex; align-items:flex-end; gap:8mm; padding-top:3mm; border-top:0.35mm solid {NAVY} }}
.pied {{ margin-top:3mm; font-size:2.2mm; color:#777; text-align:center }}
.a-confirmer {{ color:#D46B08 !important }}
.filigrane {{ position:absolute; left:0; top:40%; width:100%; text-align:center; transform:rotate(-30deg); font-size:30mm; font-weight:700;
             color:#D46B08; opacity:0.12; pointer-events:none }}
'''


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dossier = os.path.abspath(sys.argv[1])
    D = json.load(open(os.path.join(dossier, 'conformite', 'declaration.json'), encoding='utf-8'))
    modele = re.sub(r'[^A-Za-z0-9_-]', '', D['modele'])
    n_conf = len(re.findall(r'\{\{.*?\}\}', json.dumps([D[lg] for lg in D['langues']], ensure_ascii=False)))
    tmp = os.path.join(tempfile.gettempdir(), f'declaration_{modele}')
    os.makedirs(tmp, exist_ok=True)
    out = os.path.join(dossier, 'conformite')
    corps = ''.join(page(dict(D[lg], code=lg.upper()), D, dossier, n_conf > 0) for lg in D['langues'])
    html = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css(D.get("taille", 2.75))}</style></head><body>{corps}</body></html>'
    src = os.path.join(tmp, 'declaration.html')
    open(src, 'w', encoding='utf-8').write(html)
    print(f'› Déclaration UE de conformité {D["modele"]}…')
    K.run(['node', os.path.join(K.MOTEUR, 'outils.js'), 'pdf', src, os.path.join(tmp, 'declaration'), str(W), str(H), '1'])
    warn = json.load(open(os.path.join(tmp, 'declaration.controle.json'), encoding='utf-8'))
    pdf = os.path.join(out, f'{modele}_declaration_UE_conformite.pdf')
    K.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.6', '-dPDFSETTINGS=/printer',
           f'-sOutputFile={pdf}', os.path.join(tmp, 'declaration.pdf')])
    for f in os.listdir(tmp):
        if f.startswith('apercu-'):
            os.remove(os.path.join(tmp, f))
    K.run(['pdftoppm', '-r', '70', '-png', pdf, os.path.join(tmp, 'apercu')])
    ims = [Image.open(os.path.join(tmp, f)).convert('RGB') for f in sorted(os.listdir(tmp)) if f.startswith('apercu-')]
    cw, ch = ims[0].size
    planche = Image.new('RGB', (len(ims) * (cw + 16) + 16, ch + 32), (205, 210, 218))
    for i, im in enumerate(ims):
        planche.paste(im, (16 + i * (cw + 16), 16))
    planche.save(os.path.join(out, f'{modele}_declaration_UE_apercu.png'), optimize=True)
    print(f'\nPDF : {pdf}')
    if n_conf:
        print(f'⛔ {n_conf} information(s) à confirmer (en orange) : la déclaration porte la mention PROJET et ne doit pas être signée.')
    if warn:
        print(f'⚠ {len(warn)} alerte(s) de mise en page :')
        for x in warn:
            print(f'  - [{x["face"]}] {x["type"]} : {x["element"]}')
    else:
        print('✓ Aucun débordement ni chevauchement détecté.')


if __name__ == '__main__':
    main()
