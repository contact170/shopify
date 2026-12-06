# Boîte DAEWOO IF505 — caméra intérieure

**Version 3 du 02/12/2026, prête à envoyer au fournisseur.** Référence fabricant : C690 + support de table. Elle n'est imprimée nulle part : la boîte porte IF505.

- Gabarit fabricant : `C690Stand_Die_Cut` v2, avec la patte de collage ajoutée à notre demande.
  - Boîte **88 × 85 × 65 mm**.
  - Matière : 250 g carte blanche + renfort WF (250G白卡+WF加强), impression quadri.
  - Le gabarit ne prévoit pas de pelliculage.
- Caractéristiques : fiche `C690_Specification_EN` et réponses du fournisseur du 01/12/2026.
- SKU IF505, EAN 3760285866520, application Daewoo Home Connect (basée sur Tuya, comme l'exige le fournisseur).
- Contenu de la boîte (confirmé par le fournisseur) :
  - la caméra et son support de table ;
  - 2 adhésifs magnétiques pour vitre ;
  - un adaptateur secteur CE et un câble USB-C de 3 m ;
  - 4 clips de câble ;
  - le guide FR/EN.

  La carte microSD n'est pas incluse.

## Concept : deux façons de l'installer

- **Couvercle (face principale)** :
  - la caméra sur son pied ;
  - « Sur une table ou sur une vitre » et la pastille « 2 EN 1 · Support de table et adhésifs vitre inclus » ;
  - trois points forts : 3 MP, vision nocturne couleur, Wi-Fi 2,4 GHz ;
  - deux pictos : support de table et adhésifs magnétiques pour vitre.
- **Face avant** : « Deux façons de l'installer », avec deux photos d'ambiance (sur un meuble, derrière une fenêtre) et leurs légendes.
- **Côté droit** : application Daewoo Home Connect, QR code et trois engagements (sans abonnement, microSD jusqu'à 128 Go, garantie 2 ans).
- **Dos** : mentions légales complètes, importateur, logos réglementaires, EAN à demi-hauteur (barres à 50 %, largeur 85 %) et, au-dessus, un encart blanc vierge de même taille pour l'étiquette du numéro de série.
- **Côté gauche** : fiche technique FR/EN sur 12 lignes (détection : personne, mouvement) et contenu de la boîte.

## Fichiers

| Fichier | Contenu |
|---|---|
| **`IF505_DAEWOO_dossier_fournisseur.pdf`** | À envoyer **une fois la patte de collage ajoutée au gabarit** (voir plus bas). 3 pages : BAT annoté anglais/chinois, impression CMJN, vues 3D |
| `IF505_impression_CMJN.pdf` / `_RVB.pdf` | Fichier d'impression seul |
| `IF505_maquette_3D_avant.jpg` / `_arriere.jpg` | Rendus 3D |
| `IF505_faces_dessus_et_avant.png`, `IF505_face_principale.png`, `IF505_a_plat_avec_gabarit.png` | Aperçus |

## Points restant ouverts

1. **Visuel produit en haute définition.** Le fournisseur dit avoir envoyé des photos de 3000 à 5000 px. Celles reçues ici faisaient 2000 px : elles ont sans doute été compressées par la messagerie. Le détourage actuel fait 655 px de haut, ce qui reste juste mais suffisant. Avec les originaux, il faut refaire le détourage (`images/IF505_pied.png`) puis relancer le build.
2. **Pelliculage mat (option).** Il n'est pas prévu par le gabarit. Il donnerait un rendu plus haut de gamme, comme sur l'EF503 : à demander au fournisseur si vous le souhaitez.
3. **Application.** Le fournisseur n'accepte que Tuya ou une application basée sur Tuya. Daewoo Home Connect doit donc en être une : c'est ce qu'indique son lien de téléchargement, sur un domaine Tuya.

Réponses du fournisseur intégrées :
- **Vitre** : adhésifs magnétiques fournis (×2).
- **Wi-Fi** : le fournisseur confirme le bi-bande 2,4 / 5 GHz (802.11a/b/g/n, puce ATBM6132C), mais **seul le 2,4 GHz est annoncé sur la boîte** (décision du 02/12/2026).
- **Détection** : 5 m, avec ou sans vitre.
- **Vision nocturne couleur** : dès 0,01 lux grâce à l'ouverture F1.0, sans éclairage ; pas d'image dans le noir complet ; jamais de passage en noir et blanc.
- **Mode vie privée** : la caméra se coupe et n'enregistre plus.
- **Dimensions** : 56 × 56 × 42 mm, 60 g.

## Étiquette produit (à coller sur la caméra)

Dossier `etiquette/`, version 2 du 06/12/2026, **prête à envoyer au fournisseur**.

- **Format proposé** : 40 × 30 mm, coins arrondis de 1,5 mm, au dos de la caméra, entre la grille du haut-parleur et le port USB-C. Taille et emplacement à faire confirmer au fournisseur (ou à remplacer par la taille de son étiquette actuelle).
- **Impression** : papier blanc non imprimé, textes en noir seul (K), logo DAEWOO en rouge (C0 M88 Y88 K9).
- **Matière demandée** : étiquette PET ou PP blanche, adhésif permanent (usage intérieur).
- **Contenu** :
  - logo et modèle ;
  - désignation en français et en anglais ;
  - alimentation DC 5 V 1 A · USB-C (confirmée par le dirigeant le 06/12/2026) ;
  - lot de fabrication 2701DS (le même que l'EF503) ;
  - numéro de série : plage laissée en blanc, que l'usine imprime sur chaque caméra ;
  - importateur (Liz Invest SAS, adresse et e-mail), sur trois lignes ;
  - marquage CE (5 mm) et poubelle barrée avec sa barre ;
  - « Fabriqué en Chine · Made in China » ;
  - QR code de l'application, 8 × 8 mm, en bas à droite et sans légende, faute de place. Il pointe vers le même lien que la boîte. Il a été testé : il se lit même sur une image à 150 ppp.
- **Retiré par rapport à l'EF503, faute de place** : l'avertissement sur la garantie.

| Fichier | Contenu |
|---|---|
| `etiquette/IF505_etiquette_apercu.png` | Aperçu |
| `etiquette/IF505_etiquette_dossier_fournisseur.pdf` | À envoyer au fournisseur. Page 1 : BAT avec l'étiquette agrandie et cotée, et les consignes en anglais et en chinois. Page 2 : fichier d'impression à taille réelle |
| `etiquette/IF505_etiquette_impression_CMJN.pdf` | Fichier d'impression seul, textes vectorisés |

Pour régénérer l'étiquette (clé `etiquette` de `produit.json`) :

```bash
python3 packaging/_moteur/etiquette.py packaging/IF505
```

Point à confirmer par le fournisseur : **la taille et l'emplacement** de l'étiquette sur la caméra (le BAT le lui demande).

## Guide d'installation rapide

Dossier `guide/`, version 1 du 06/12/2026, **en brouillon** : la déclaration de conformité attend le certificat CE de la C690. Livret A5 de 24 pages : 12 pages en français, puis les 12 mêmes pages en anglais, dans le style du guide de l'EF503.

Sources : notice fournisseur de la C690 (`guide/sources/notice_fournisseur_C690.pdf`), notice du support d'angle (`guide/sources/notice_support_angle_vitre.pdf`) et fiche `C690_Specification_EN`.

Pages :
1. couverture ;
2. garantie limitée à deux ans ;
3. précautions d'utilisation (caméra d'intérieur, −10 °C à +55 °C, respect de la vie privée à travers une vitre) et entretien ;
4. recyclage et déclaration de conformité UE ;
5. contenu de l'emballage et caractéristiques ;
6. présentation de la caméra (dessin du fournisseur, légendes traduites), voyant lumineux, carte microSD et bouton reset (5 secondes) ;
7. installation de l'application, puis étape 1 de la connexion (branchement) ;
8. étapes 2 et 3 : ajout par Bluetooth avec la capture de l'application (« Caméra IF505 »), caméra non détectée, nom de la caméra. La C690 ne s'appaire que par Bluetooth : pas de méthode QR code ;
9. interface de l'application et dépannage (5 cas, d'après la FAQ du fournisseur) ;
10. installation sur une vitre en 4 étapes illustrées, et remarque sur le double vitrage ;
11. installation sur une table ou une surface métallique, puis **support d'angle pour vitre en option** (20°, vendu séparément) ;
12. dos de couverture.

Les dessins viennent de la notice du fournisseur, rendus sans leur texte anglais (`gs -dFILTERTEXT`), puis légendés en français et en anglais.

| Fichier | Contenu |
|---|---|
| `guide/IF505_guide_installation_FR_EN.pdf` | PDF numérique (lecture à l'écran, site, relecture) |
| `guide/IF505_guide_impression_CMJN.pdf` | PDF d'impression (fond perdu de 3 mm), généré seulement quand toutes les informations à confirmer sont renseignées |
| `guide/IF505_guide_apercu.png` | Planche de toutes les pages |
| `guide/contenu.json` | Texte de toutes les pages |
| `guide/images/` | Dessins extraits de la notice du fournisseur, et captures « Ajouter un appareil » avec la vignette et le nom de l'IF505 |

Informations encore à confirmer (en orange, à remplacer dans `contenu.json`) :
- **déclaration de conformité** : normes appliquées et puissances Wi-Fi et Bluetooth, à reprendre du certificat CE (RED) de la C690. Il faut aussi son certificat RoHS ;
- **Wi-Fi 5 GHz** : la C690 est bi-bande, mais le guide ne parle que du 2,4 GHz, comme la boîte. Si le 5 GHz reste actif, ses bandes et sa puissance doivent figurer dans la déclaration.

Choix faits d'après la notice du fournisseur, à valider : reset de 5 secondes, appairage par Bluetooth seulement, carte microSD de 128 Go maximum (la fiche dit 256 Go, la boîte 128 Go).

Pour régénérer le guide :

```bash
python3 packaging/_moteur/guide.py packaging/IF505 --brouillon   # PDF numérique et aperçu
python3 packaging/_moteur/guide.py packaging/IF505               # + PDF d'impression si tout est confirmé
```

## Historique

- **Guide v1 (06/12/2026)** : première version du guide d'installation rapide FR/EN, en brouillon (déclaration de conformité à compléter).
- **Étiquette v2 (06/12/2026)** : ajout du QR code de l'application (8 mm, en bas à droite, option `qr_position: "bas"`) ; l'importateur passe sur trois lignes.
- **Étiquette v1 (06/12/2026)** : première version de l'étiquette produit, 40 × 30 mm, sans QR code ni avertissement ; alimentation DC 5 V 1 A, lot 2701DS.
- **v3 (02/12/2026)** : 5 GHz retiré (Wi-Fi 2,4 GHz seul) ; « véhicule » retiré de la détection ; au dos, EAN à demi-hauteur et encart blanc de même taille pour le numéro de série (options `ean_hauteur: 0.5` et `emplacement_numero_serie: true`).
- **v2 (01/12/2026)** : réponses du fournisseur intégrées, nouveau gabarit avec patte de collage.

## Régénérer

```bash
python3 packaging/_moteur/construire.py packaging/IF505
```
