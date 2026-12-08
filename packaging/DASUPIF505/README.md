# Support d'angle pour vitre de la caméra IF505 (DASUPIF505)

Accessoire de la caméra IF505, vendu séparément : c'est le support annoncé page 11 du guide IF505. Il se colle à l'intérieur, sur la vitre, et incline la caméra de 20° (vers le haut, le bas, la gauche ou la droite selon le sens de collage). Il vient du fournisseur de l'IF505.

- **SKU proposé** : `DASUPIF505`, à valider.
  - `DA` : préfixe des accessoires de la boutique (comme `DAADAPTSA501` ou `DASDB501`) ;
  - `SUP` : support ;
  - `IF505` : la caméra compatible.
  - Il ne finit ni par `C` ni par `P2`/`P3`, que la boutique réserve aux configurateurs et aux packs.
- **EAN** : aucun pour l'instant. Il n'en faut un que pour une vente sur une place de marché (Amazon, Cdiscount…). Le numéro suivant de la plage GS1 de l'IF505 et de l'EF503 serait 3760285866537 : à vérifier dans le compte GS1 avant de l'attribuer.
- **Référence du fournisseur** : sa notice porte le numéro F92000000010480. Elle est dans `../IF505/guide/sources/notice_support_angle_vitre.pdf`.

## Réglementation

- **Pas de marquage CE, pas de poubelle barrée DEEE.** C'est un produit passif, sans électronique : aucune directive « CE » ne s'applique, et apposer le logo CE serait donc interdit.
- **Sécurité générale des produits (règlement (UE) 2023/988, GPSR).** La notice contient ce qu'il exige :
  - l'identification du produit (Réf. DASUPIF505) ;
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
| `guide/DASUPIF505_notice_installation_FR_EN.pdf` | PDF numérique (lecture à l'écran, fiche produit du site) |
| `guide/DASUPIF505_notice_dossier_fournisseur.pdf` | **À envoyer à l'usine** : fiche d'impression anglais / chinois, puis le fichier d'impression |
| `guide/DASUPIF505_notice_impression_CMJN.pdf` | PDF d'impression : CMJN, textes vectorisés, texte noir en noir seul, fond perdu de 3 mm (76 × 91 mm) |
| `guide/DASUPIF505_notice_apercu.png` | Planche des 8 pages |
| `guide/contenu.json` | Texte de toutes les pages et réglages du petit format |
| `guide/images/schema_angle_20.svg` | Schéma vu de côté (textes remplacés selon la langue) |
| `guide/images/support_angle_detoure.png` | Dessin du support (notice du fournisseur) sur fond transparent, pour la couverture |
| `message_fournisseur.md` | Message d'envoi de la notice au fournisseur |

À confirmer par le fournisseur (questions dans `message_fournisseur.md`) :
- le contenu du sachet : un support avec son adhésif déjà posé ? un adhésif de rechange ?
- l'emballage, pour le Triman ;
- la photo de la notice imprimée avant la production.

## Régénérer

```bash
python3 packaging/_moteur/guide.py packaging/DASUPIF505 --brouillon   # PDF numérique et aperçu
python3 packaging/_moteur/guide.py packaging/DASUPIF505               # + PDF d'impression et dossier fournisseur
```

Si le SKU change : modifier `modele` et `sku` dans `produit.json` et la ligne « Réf. » de `guide/contenu.json` (dernière page anglaise), renommer le dossier, puis régénérer.
