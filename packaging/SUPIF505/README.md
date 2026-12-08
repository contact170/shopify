# Support d'angle pour vitre de la caméra IF505 (SUPIF505)

Accessoire de la caméra IF505, vendu séparément : c'est le support annoncé page 11 du guide IF505. Il se colle à l'intérieur, sur la vitre, et incline la caméra de 20° (vers le haut, le bas, la gauche ou la droite selon le sens de collage). Il vient du fournisseur de l'IF505.

- **SKU : `SUPIF505`** (choisi par le dirigeant le 08/12/2026).
- **EAN : 3760285866537**, fourni par le dirigeant le 08/12/2026. Le code-barres fourni a été contrôlé barre par barre : il correspond bien à ce numéro.
- **Référence du fournisseur** : sa notice porte le numéro F92000000010480. Elle est dans `../IF505/guide/sources/notice_support_angle_vitre.pdf`.

## Réglementation

- **Pas de marquage CE, pas de poubelle barrée DEEE.** C'est un produit passif, sans électronique : aucune directive « CE » ne s'applique, et apposer le logo CE serait donc interdit.
- **Sécurité générale des produits (règlement (UE) 2023/988, GPSR).** La notice contient ce qu'il exige :
  - l'identification du produit (Réf. SUPIF505) ;
  - l'importateur avec son adresse postale et son e-mail (adresse de `_moteur/marque.json`) ;
  - le pays d'origine ;
  - les consignes de pose et de sécurité en français.
- **Triman et Info-tri** pour l'emballage de l'accessoire : même point ouvert que pour les boîtes IF505 et EF503. Il faut d'abord connaître l'emballage (sachet ou boîte, matière), demandé au fournisseur.

## Notice

Version 1 du 08/12/2026, **prête à imprimer**. Même format que la notice du fournisseur : **70 × 85 mm, 8 pages**, livret agrafé. Elle la remplace.

Pages :
1. couverture bilingue ;
2. présentation : le principe des 20°, un schéma vu de côté (support collé partie épaisse en bas ou en haut) et un exemple ;
3. pose en 5 étapes, d'après la notice du fournisseur :
   - ajouter la caméra à l'application ;
   - nettoyer la vitre ;
   - choisir le sens ;
   - coller en appuyant fermement ;
   - fixer l'avant de la caméra ;
4. précautions : vitre propre, réglage en douceur, pas de lumière forte, entretien, respect de la vie privée, et la remarque sur le double vitrage du guide IF505 ;
5. à 7. les mêmes pages en anglais ;
8. dos : identification, importateur, origine, site.

| Fichier | Contenu |
|---|---|
| `guide/SUPIF505_notice_installation_FR_EN.pdf` | PDF numérique (lecture à l'écran, fiche produit du site) |
| `guide/SUPIF505_notice_dossier_fournisseur.pdf` | **À envoyer à l'usine** : fiche d'impression anglais / chinois, puis le fichier d'impression |
| `guide/SUPIF505_notice_impression_CMJN.pdf` | PDF d'impression : CMJN, textes vectorisés, texte noir en noir seul, fond perdu de 3 mm (76 × 91 mm) |
| `guide/SUPIF505_notice_apercu.png` | Planche des 8 pages |
| `guide/contenu.json` | Texte de toutes les pages et réglages du petit format |
| `guide/images/schema_angle_20.svg` | Schéma vu de côté (textes remplacés selon la langue) |
| `guide/images/support_angle_detoure.png` | Dessin du support (notice du fournisseur) sur fond transparent, pour la couverture |
| `message_fournisseur.md` | Message d'envoi de la notice au fournisseur |

À confirmer par le fournisseur (questions dans `message_fournisseur.md`) :
- le contenu du sachet : un support avec son adhésif déjà posé ? un adhésif de rechange ?
- l'emballage, pour le Triman ;
- la photo de la notice imprimée avant la production.

## Étiquette produit (emballage)

Étiquette standard à coller sur chaque sachet : logo DAEWOO, titre en français et en anglais, caméra compatible, SKU et code-barres EAN-13. Moteur : `_moteur/etiquette_ean.py`, réglages dans la clé `etiquette_ean` de `produit.json`.

- **70 × 37 mm**, coins droits : c'est le format des planches A4 de 24 étiquettes (référence courante : Avery 3474).
- Code-barres à 85 % de la taille nominale GS1 (le minimum est 80 %), avec ses marges blanches. Son contenu a été vérifié sur le fichier d'impression.
- Noir en noir seul, logo en rouge Daewoo.

| Fichier | Usage |
|---|---|
| `etiquette/SUPIF505_etiquette_ean_planche_A4.pdf` | **Impression au bureau** : 24 étiquettes sur une planche A4 70 × 37 mm. Imprimer à 100 % (« taille réelle »), sans ajustement à la page. |
| `etiquette/SUPIF505_etiquette_ean_dossier_fournisseur.pdf` | **Si l'usine colle l'étiquette** : BAT anglais / chinois, puis le fichier d'impression |
| `etiquette/SUPIF505_etiquette_ean_impression_CMJN.pdf` | Fichier d'impression 1:1 (imprimeur ou imprimante d'étiquettes) |
| `etiquette/SUPIF505_etiquette_ean_apercu.png` | Aperçu |

## Régénérer

```bash
python3 packaging/_moteur/guide.py packaging/SUPIF505 --brouillon   # PDF numérique et aperçu
python3 packaging/_moteur/guide.py packaging/SUPIF505               # + PDF d'impression et dossier fournisseur
python3 packaging/_moteur/etiquette_ean.py packaging/SUPIF505       # étiquette EAN (aperçu, planche A4, dossier fournisseur)
```

Si le SKU change : modifier `modele` et `sku` dans `produit.json` et la ligne « Réf. » de `guide/contenu.json` (dernière page anglaise), renommer le dossier, puis régénérer la notice et l'étiquette.
