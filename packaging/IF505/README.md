# Boîte DAEWOO IF505 — caméra intérieure

**En attente du fournisseur (30/11/2026)** : le support magnétique pour vitre n'est pas livré selon le dirigeant, alors que la fiche du fabricant mentionne « magnetic clips ×2 ». Les mentions liées à la vitre s'affichent en orange et le dossier fournisseur est bloqué. Questions au fournisseur dans `message_fournisseur.md` (anglais et chinois) : patte de collage, contenu exact de la boîte, Wi-Fi bi-bande (doute du dirigeant), distance de détection avec et sans vitre, fonctionnement de la vision nocturne. Le Wi-Fi 5 GHz et la vision nocturne couleur sont aussi en orange en attendant sa réponse.

Version 1 du 30/11/2026. Référence fabricant : C690. Elle n'est imprimée nulle part : la boîte porte IF505.

- Gabarit fabricant : `C690Stand_Die_Cut`, boîte **88 × 85 × 65 mm**.
- Caractéristiques : fiche fabricant C690, onglet « TC692 TC693 » du fichier Excel. Le premier onglet décrit un autre modèle, le C680.
- SKU IF505, EAN 3760285866520, application Daewoo Home Connect.

## Concept : deux façons de l'installer

- **Couvercle (face principale)** :
  - la caméra sur son pied ;
  - « Sur une table ou sur une vitre » et la pastille « 2 EN 1 · 2 supports inclus » ;
  - trois points forts : 3 MP, vision nocturne couleur, Wi-Fi 2,4 / 5 GHz ;
  - deux pictos : support de table et support vitre aimanté.
- **Face avant** : « Deux façons de l'installer », avec deux photos d'ambiance (sur un meuble, derrière une fenêtre) et leurs légendes.
- **Côté droit** : application Daewoo Home Connect, QR code et trois engagements (sans abonnement, microSD jusqu'à 256 Go, garantie 2 ans).
- **Dos** : mentions légales complètes, importateur, EAN et logos réglementaires.
- **Côté gauche** : fiche technique FR/EN sur 14 lignes.

## Fichiers

| Fichier | Contenu |
|---|---|
| **`IF505_DAEWOO_dossier_fournisseur.pdf`** | À envoyer **une fois la patte de collage ajoutée au gabarit** (voir plus bas). 3 pages : BAT annoté anglais/chinois, impression CMJN, vues 3D |
| `IF505_impression_CMJN.pdf` / `_RVB.pdf` | Fichier d'impression seul |
| `IF505_maquette_3D_avant.jpg` / `_arriere.jpg` | Rendus 3D |
| `IF505_faces_dessus_et_avant.png`, `IF505_face_principale.png`, `IF505_a_plat_avec_gabarit.png` | Aperçus |

## Points à vérifier

1. **Gabarit sans patte de collage.** Le BAT demande au fabricant, en anglais et en chinois, d'en ajouter une et de renvoyer le gabarit corrigé. Une fois ce gabarit reçu, relancer le build.
2. **Contenu de la boîte.** Le support de table est livré, et le dirigeant indique que le support magnétique ne l'est pas. La fiche du fabricant cite pourtant « magnetic clips ×2 » : la question lui est posée. Selon sa réponse, on garde l'usage vitre ou on le retire.
3. Usage intérieur uniquement, sans fixation murale (confirmé). **Vision nocturne couleur** (ouverture F1.0, 0,01 lux) : la caméra n'a pas d'infrarouge. La boîte écrit donc « en faible luminosité », pas « dans le noir complet ».
4. **microSD.** La boîte affiche 128 Go, comme demandé par le dirigeant le 30/11/2026 ; la fiche du fabricant indique 256 Go maximum.
5. **Indice d'étanchéité.** La fiche dit « IP54, not waterproof » : rien n'est indiqué sur la boîte, c'est une caméra d'intérieur.
6. **Photo de la fenêtre.** Elle montre une plaque bleu foncé devant la caméra : vérifier qu'elle correspond bien au support vitre livré.
7. **Qualité du visuel produit.** Il fait 655 px de haut. C'est suffisant, mais une photo de 2000 px serait plus sûre.
8. **Format compact.** Les caractéristiques sont en français et en anglais seulement.

## Régénérer

```bash
python3 packaging/_moteur/construire.py packaging/IF505
```
