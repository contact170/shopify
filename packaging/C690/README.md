# Boîte DAEWOO C690 — caméra intérieure (BROUILLON de design)

> **Brouillon du 30/11/2026, à ne pas envoyer au fournisseur.** Le nom, l'EAN (`0000000000000` provisoire) et les caractéristiques sont à confirmer. Les champs inconnus s'affichent en orange sur la boîte.

Format du fabricant : gabarit `C690Stand_Die_Cut`, boîte **88 × 85 × 65 mm** (mesurée 87,6 × 84,6 × 64,6 mm).

## Concept : deux façons de l'installer

- **Couvercle (face principale)** : la caméra sur son pied, « Sur une table ou sur une vitre », pastille « 2 EN 1 · 2 supports inclus ». En bas, deux pictos : support de table et support vitre aimanté.
- **Face avant** : « Deux façons de l'installer ». Deux photos d'ambiance, sur un meuble et derrière une fenêtre, chacune avec sa légende.
- **Côté droit** : application, QR code et engagements de la marque.
- **Dos** : mentions légales, importateur, EAN et logos réglementaires (version compacte).
- **Côté gauche** : fiche technique FR/EN, à compléter.

## Fichiers

| Fichier | Contenu |
|---|---|
| `C690_maquette_3D_avant.jpg` / `_arriere.jpg` | Rendus 3D de la boîte fermée |
| `C690_faces_dessus_et_avant.png` | Le couvercle et la face « deux usages », côte à côte |
| `C690_face_principale.png` | Couvercle seul |
| `C690_a_plat_avec_gabarit.png` | Aperçu à plat sur le gabarit |
| `images/` | Caméra sur pied détourée depuis la photo du fabricant, photos d'usage |

## À fournir pour finaliser

1. Nom commercial Daewoo, SKU, EAN-13.
2. Fiche technique : résolution, vision nocturne, audio, stockage, réseau, dimensions et poids, application.
3. Contenu exact de la boîte : adaptateur secteur, longueur du câble, support de table, support vitre (plaque, aimant…).
4. **Gabarit : il n'y a pas de patte de collage.** À faire corriger par le fabricant, sinon la boîte ne peut pas être montée.
5. La matière du carton (le gabarit ne l'indique pas).
6. Si possible, un visuel produit en plus haute définition : 2000 px de haut contre 655 px aujourd'hui, ce qui reste suffisant mais tout juste.

Petit format : les caractéristiques en espagnol et en allemand ne tiennent pas. Le dos garde le français et l'anglais, les mentions légales complètes et l'EAN à 85 %.

## Régénérer

```bash
python3 packaging/_moteur/construire.py packaging/C690 --brouillon
```
