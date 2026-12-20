# Créas publicitaires Daewoo Security (décembre 2026)

Visuels Meta et vidéos YouTube, construits en HTML/CSS avec la charte du site
(bleu nuit `#09112C`, jaune `#FFD84D`, rouge `#C8102E`, polices Instrument Sans et Poppins),
puis rendus en images et en vidéos par Chromium (Playwright).

## Ce qui est livré (`export/`)

| Dossier | Contenu |
|---|---|
| `export/meta-noel/` | 10 visuels « Offre de Noël », en 1080×1350 (fil, 4:5) et 1080×1920 (Stories/Reels, 9:16) |
| `export/meta-alma/` | 10 visuels « paiement en plusieurs fois avec Alma », mêmes formats |
| `export/youtube/` | 10 vidéos MP4 1920×1080, 30 i/s, H.264, avec musique (AAC 48 kHz stéréo, −14 LUFS) |
| `export/youtube/miniatures/` | 10 miniatures YouTube 1280×720 (JPEG) |

## Sources

- `shared/daewoo.css` : la charte (couleurs, typo, cartes produit, pastilles, mentions).
- `shared/deco.js` : format (`?f=45`, `?f=916`), guirlande, neige, nœud cadeau.
- `shared/motion.css` + `shared/motion.js` : le moteur de motion design. Chaque scène
  (`<section class="sc" data-t="début-fin">`) anime ses éléments en CSS (`.up`, `.mask`,
  `.pop`, `.monte`…, décalage local `--d`) ; `motion.js` met tout en pause et positionne
  les animations image par image (`seek(t)`), ce qui donne un rendu exact et sans saccade.
  Les compteurs s'écrivent `<span data-compte="1440" data-at="0.8" data-duree="2">0</span>`.
- `meta/noel/N01…N10.html`, `meta/alma/A01…A10.html` : les visuels Meta.
- `youtube/V01…V10.html` : les vidéos ; `youtube/miniatures.html?n=1…10` : les miniatures.
- `assets/` : polices et photos produits (reprises du site).

Pour voir une vidéo en direct dans le navigateur : ouvrir `youtube/V01-offre-noel.html?play`.

## Regénérer

```bash
# Visuels Meta (4:5 et 9:16)
node tools/render-stills.js export/meta-noel meta/noel/*.html
node tools/render-stills.js export/meta-alma meta/alma/*.html

# Une vidéo (environ 4 min de calcul pour 30 s)
node tools/render-video.js youtube/V01-offre-noel.html export/youtube/V01-offre-noel.mp4

# Contrôle rapide : quelques images d'une vidéo
node tools/render-video.js youtube/V01-offre-noel.html x --stills 2,8,15 --out /tmp/controle

# Miniatures YouTube
node tools/render-miniatures.js export/youtube/miniatures
```

Prérequis : Node 18+, Playwright avec Chromium, Python 3 avec Pillow, ffmpeg.

## Musique

Chaque vidéo a sa musique instrumentale, générée sur Higgsfield (ElevenLabs Music v2.5).
Les consignes sont dans `tools/musique-prompts.json` et les fichiers d'origine dans `musique/`.
Pour refaire le mixage (par exemple après avoir regénéré une vidéo, qui ressort muette) :

```bash
python3 tools/ajout-musique.py export/youtube/V09-dissuasion.mp4 musique/V09-dissuasion.mp3
```

Le script retire le silence de tête et ajuste très légèrement le tempo (moins de 8 %,
hauteur conservée) pour que l'accord final tombe sur le logo de fin. Si l'écart est
plus grand (V03), il coupe la musique avec un fondu. Il normalise le volume à −14 LUFS,
le niveau de lecture YouTube, et limite les crêtes. L'image n'est pas réencodée.
Prérequis supplémentaire : ffmpeg compilé avec Rubber Band.

## Règles suivies

- Alma : 3× et 4× sans frais affichés avec les montants calculés comme le site
  (dernières échéances arrondies au centime inférieur, première échéance qui absorbe l'écart).
  Le 10× est toujours accompagné de « Un crédit vous engage et doit être remboursé.
  Vérifiez vos capacités de remboursement avant de vous engager. » et n'affiche aucun
  montant tant que le TAEG n'est pas connu (les 7,34 % de frais client Alma ne sont pas
  un TAEG).
- Prix barrés : prix du même équipement composé avec le configurateur du site
  (métachamp `custom.prix_reference`), mention présente sur chaque création concernée.
- Chiffres repris du site et des fiches produits uniquement. Sirènes : 110 dB, chiffre
  confirmé par Daewoo le 20/12/2026 (V09, N03). Batterie de secours : formulation vague
  volontaire (« selon le modèle »), l'autonomie dépend de la centrale.
- Offre de Noël : prolongée jusqu'au jeudi 31 décembre 2026, 23 h 59 (N09).
