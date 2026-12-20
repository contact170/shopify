# Créas publicitaires Daewoo Security (décembre 2026)

Visuels Meta et vidéos YouTube, construits en HTML/CSS avec la charte du site
(bleu nuit `#09112C`, jaune `#FFD84D`, rouge `#C8102E`, polices Instrument Sans et Poppins),
puis rendus en images et en vidéos par Chromium (Playwright).

## Ce qui est livré (`export/`)

| Dossier | Contenu |
|---|---|
| `export/meta-noel/` | 10 visuels « Offre de Noël », en 1080×1350 (fil, 4:5) et 1080×1920 (Stories/Reels, 9:16) |
| `export/meta-alma/` | 10 visuels « paiement en plusieurs fois avec Alma », mêmes formats |
| `export/youtube/` | 10 vidéos MP4 1920×1080, 30 i/s, H.264 (piste audio silencieuse) |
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

## Musique (à faire)

Les vidéos sortent avec une piste audio muette. Une musique instrumentale par vidéo
est prévue dans `tools/musique-prompts.json` (consigne, durée), à générer avec
ElevenLabs Music v2.5 sur Higgsfield (environ 50 crédits pour les 10 pistes).
Une fois les fichiers posés dans `musique/` (ex. `musique/V01-offre-noel.mp3`) :

```bash
for v in export/youtube/V*.mp4; do n=$(basename "$v" .mp4); bash tools/ajout-musique.sh "$v" "musique/$n.mp3"; done
```

Le script coupe la musique à la durée de la vidéo, ajoute un fondu d'entrée et de
sortie, normalise le volume à −14 LUFS (niveau de lecture YouTube) et ne réencode
pas l'image. Avant diffusion, vérifier que l'offre Higgsfield utilisée autorise
l'usage commercial des musiques générées.

## Règles suivies

- Alma : 3× et 4× sans frais affichés avec les montants calculés comme le site
  (dernières échéances arrondies au centime inférieur, première échéance qui absorbe l'écart).
  Le 10× est toujours accompagné de « Un crédit vous engage et doit être remboursé.
  Vérifiez vos capacités de remboursement avant de vous engager. » et n'affiche aucun
  montant tant que le TAEG n'est pas connu.
- Prix barrés : prix du même équipement composé avec le configurateur du site
  (métachamp `custom.prix_reference`), mention présente sur chaque création concernée.
- Chiffres repris du site et des fiches produits uniquement. Pas de chiffre de décibels
  dans les vidéos : la page d'accueil annonce 110 dB alors que les fiches sirènes indiquent
  100 à 105 dB, à trancher avant de l'ajouter.
