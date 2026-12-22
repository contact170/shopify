# Moteur de boîtes Daewoo

Ce moteur sert à l'agent `/boite-produit` (`.claude/skills/boite-produit/SKILL.md`). Il produit la boîte d'un produit dans la charte Daewoo à partir de trois éléments :
- le gabarit PDF du fabricant ;
- une fiche `produit.json` ;
- le visuel produit détouré.

## Commandes

```bash
# 1. Lire le gabarit du fabricant → gabarit.json + gabarit_apercu.png (faces repérées automatiquement)
python3 packaging/_moteur/gabarit.py <gabarit.pdf> packaging/<MODELE>

# 2. Rendu rapide avec contrôles automatiques (débordements, chevauchements, zones réservées)
python3 packaging/_moteur/construire.py packaging/<MODELE> --brouillon

# 3. Tous les livrables : dossier fournisseur, PDF CMJN/RVB, rendus 3D, aperçus
python3 packaging/_moteur/construire.py packaging/<MODELE>

# Étiquette à coller sur l'appareil, puis guide d'installation rapide
python3 packaging/_moteur/etiquette.py packaging/<MODELE>
python3 packaging/_moteur/guide.py packaging/<MODELE> [--brouillon] [--source <dossier>]   # --source : autre sous-dossier que guide/ (ex. guide_complet)
python3 packaging/_moteur/etiquette_ean.py packaging/<MODELE> [--brouillon]   # étiquette standard SKU + EAN (emballage, stock)
python3 packaging/_moteur/declaration.py packaging/<MODELE>
```

Prérequis :
- Python 3 avec `pillow`, `numpy` et `segno` ;
- Node avec Playwright (Chromium) ;
- Ghostscript ;
- poppler-utils.

## Contenu

| Fichier | Rôle |
|---|---|
| `gabarit.py` | Lit les traits du PDF fabricant (découpe, cotes, languette, repères) et détecte la bande de 4 côtés, le couvercle, le rabat intérieur, la patte de collage et les zones réservées. Propose une attribution des faces. |
| `construire.py` | Modèles de faces (`hero`, `argument`, `application`, `dos`, `fiche`, `rabat`, `identite`) qui s'adaptent aux dimensions (paysage ou portrait), éclairages opaques, EAN-13 et QR code vectoriels, contrôles automatiques, BAT annoté en anglais et en chinois, rendus 3D, conversion CMJN avec textes vectorisés. |
| `marque.json` | Constantes de marque : couleurs, importateur, mentions légales, garantie, application, rabat. Un `produit.json` peut en surcharger n'importe quelle clé. |
| `ean.py` | Encodage EAN-13 et clé de contrôle. |
| `etiquette.py` | Étiquette signalétique à coller sur l'appareil : modèle, alimentation, date de fabrication, importateur, CE, DEEE et QR code. Elle utilise la clé `etiquette` de `produit.json`. Produit un BAT anglais/chinois et un PDF CMJN où le noir est imprimé en noir seul (K). Petite étiquette : `qr: 0` retire le QR code, `qr_position: "bas"` le place seul en bas à droite, `avertissement: []` l'avertissement, `position` précise l'emplacement. Une valeur entre `{{…}}` (en orange) bloque les fichiers fournisseur. |
| `etiquette_ean.py` | Étiquette produit standard pour l'emballage ou le stock : logo, titre FR/EN, ligne facultative (ex. caméra compatible), SKU et code-barres EAN-13 vectoriel (clé de contrôle vérifiée, grossissement 85 % par défaut, minimum 80 %). Clé `etiquette_ean` de `produit.json`, 70 × 37 mm par défaut. Produit un aperçu, un fichier d'impression 1:1 en noir seul + rouge Daewoo, un BAT anglais / chinois et une planche A4 de 24 étiquettes pour l'impression au bureau. |
| `guide.py` | Guide d'installation rapide : livret A5 en français et en anglais, dans le style du guide W512MW (bleu marine). Le texte de chaque page est dans `<MODELE>/guide/contenu.json` (blocs : texte, puces, étapes, captures de l'application dans un cadre de téléphone, encadrés, schéma de raccordement, perçage, garantie, DEEE, déclaration UE, photo annotée, illustration avec texte à côté, illustrations côte à côte…). Les informations à confirmer s'écrivent entre `{{…}}` : elles s'affichent en orange et bloquent le PDF d'impression. Produit un PDF numérique, une planche d'aperçu et, une fois tout confirmé, un PDF d'impression CMJN avec fond perdu de 3 mm (texte noir et gris en noir seul, couleurs par profil ICC, images ni réduites ni recompressées en JPEG ; nécessite `pip install pikepdf`) et un dossier fournisseur : fiche d'impression anglais / chinois (format, reliure, papier, ordre des pages, vignettes) suivie du PDF d'impression. **Petit format** (notice d'accessoire, ex. `SUPIF505`, 70 × 85 mm) : clé `format` de `contenu.json` (largeur, hauteur, échelle appliquée aux blocs dessinés pour l'A5, marges, zone de sécurité), pages `couverture_simple` et `dos_infos` (`@importateur` insère l'adresse de `marque.json`), bloc `svg` (schéma dont les textes suivent la langue), clés `css`, `fichier` (préfixe des livrables) et `impression` (textes de la fiche d'impression). Sans ces clés, le livret reste en A5 comme avant. Blocs ajoutés pour le livret IF505 (74 × 85 mm, 32 pages) : `qr` (QR code vectoriel vers une adresse, avec titre et texte, dans un encadré ; options `taille`, `ecart`, `marge`) et `ce_simple` (logo CE et déclaration simplifiée de l'annexe VII de la RED ; options `logo`, `ecart`, `marge`). Les blocs `garantie` (`icone`, `taille`) et `deee` (`logo`, `largeur`, `ecart`, `marge`) acceptent des tailles pour les petits formats. Option `--source <dossier>` : lit `<MODELE>/<dossier>/contenu.json` et écrit les livrables dans ce dossier (ex. `IF505/guide_complet`, ancien guide A5 conservé pour le site). |
| `declaration.py` | Déclaration UE de conformité (directive 2014/53/UE, annexe VI) en français et en anglais, A4, signée par LIZ INVEST SAS. Le texte est dans `<MODELE>/conformite/declaration.json`. Tant qu'une information est entre `{{…}}`, la déclaration porte la mention « PROJET ». Option `taille` (mm, 2,75 par défaut) pour réduire le corps du texte si une page déborde. |
| `outils.js` | Rendu Playwright (PDF, PNG, contrôles) et captures. |
| `assets/` | Logo DAEWOO et logos réglementaires vectorisés, badges des stores, icône de l'application, polices Poppins et Noto Sans SC (sous-ensemble, complété automatiquement par npm si un caractère manque), icônes Lucide (licence ISC). Le sous-dossier `assets/guide/` contient les éléments du guide : captures de l'application en français et en anglais (attention : 180 à 216 px de large, extraites du guide W512MW, trop petites pour une impression nette ; à remplacer par des captures d'origine d'au moins 1080 px de large), fond de couverture, main et téléphone, pictos d'entretien, bouclier de garantie, schéma de perçage, signature. |

## Tests de référence

- **EF503** (`packaging/EF503/`) : boîte 228 × 149 × 93 mm, couvercle principal. Le moteur reproduit la boîte v2 validée le 27/11/2026, sans aucune alerte.
- **Boîte haute fictive** (110 × 70 × 190 mm, testée le 27/11/2026) :
  - face principale en portrait ;
  - schéma vertical ;
  - dos empilé ;
  - fiche sur une colonne ;
  - application sur le couvercle ;
  - rabat compact.

Après toute modification du moteur, relancer EF503 en `--brouillon` et comparer ses faces avec `packaging/EF503/EF503_face_principale.png`.

Après toute modification de `guide.py`, régénérer les guides IF505 et EF503 et comparer leurs pages à la version précédente (pixel par pixel) : seule la date de la fiche d'impression doit changer.
