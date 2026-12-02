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

## Historique

- **v3 (02/12/2026)** : 5 GHz retiré (Wi-Fi 2,4 GHz seul) ; « véhicule » retiré de la détection ; au dos, EAN à demi-hauteur et encart blanc de même taille pour le numéro de série (options `ean_hauteur: 0.5` et `emplacement_numero_serie: true`).
- **v2 (01/12/2026)** : réponses du fournisseur intégrées, nouveau gabarit avec patte de collage.

## Régénérer

```bash
python3 packaging/_moteur/construire.py packaging/IF505
```
