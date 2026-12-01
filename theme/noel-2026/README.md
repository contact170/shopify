# Fin du Black Friday et Offre de Noël (01/12/2026)

Copie de thème : « Noël et fin BF 01122026 (Claude) » (210450088276), faite
depuis le thème en ligne « Page Cloud responsabilité 30112026 (Claude) ».

## Nouveaux fichiers
- `snippets/noel-offre.liquid` : bloc « Offre de Noël » (guirlande lumineuse,
  neige légère, prix de la variante la moins chère et prix barré
  `custom.prix_reference`, nœud rouge et étiquette −% sur la photo). Listes
  séparées par une nouvelle ligne ou par « | ».
- `sections/noel-accueil.liquid` : section d'accueil qui rend le bloc, tous les
  textes réglables dans l'éditeur, date de fin facultative.
- `images/noel-*.jpg` : photos du pack (une par centrale) avec la pastille
  « Offre de Noël » à la place de « Offre Ultime ». Elles ont remplacé les
  images du produit (mêmes médias, liens aux variantes conservés).

## Fichiers modifiés dans la copie
- `templates/index.json` : section `noel_offre` en tête ; `bf_home` et
  `bf_w503` désactivées ; bloc des packs 2026 sans « Black Friday » ni badges
  de bon d'achat (`bf: false`, `promo` vides).
- `templates/collection.black-friday.json` (page « Offres du moment ») : titre
  « Offres du moment », plus de compte à rebours, de bon d'achat, d'encart
  Finale, d'étapes ni de FAQ Black Friday.
- `sections/bf-collection.liquid` : encart Ultime remplacé par le bloc Noël
  (version compacte), badge « Offre de Noël » sur la carte du pack, couleurs
  noir et jaune remplacées par le bleu nuit et l'or de la marque.
- `sections/pack-gamme.liquid` (bloc `ult`) : nom « Offre de Noël », plus de
  date « jusqu'au 1er décembre 9h », accent rouge.
- `sections/header-group.json` : bandeau d'annonce « Offre de Noël » (dès
  399,90 €, lien vers la fiche), message Finale retiré.
- `sections/psi-bandeau.liquid` : jour et heure de fin en heure de Paris.
- Formulaire de contact natif repris (6 fichiers de `theme/contact-natif-2026`).
- `templates/product.w503.json` : case `duo_offer` cochée (offre « 2e caméra
  à −50 % » réaffichée, remise automatique réactivée le 01/12).

## Vidéos Moast de l'Offre de Noël (01/12)
Copie « Vidéos Offre de Noël 01122026 (Claude) » (210458739028).
- `sections/pack-gamme.liquid` : nouveau réglage « Emplacement des vidéos »
  (`videos_place`) : « Sous la description du pack » (`bas`, par défaut,
  comportement d'avant) ou « Sous les photos » (`galerie`) : sur ordinateur,
  les vidéos passent dans la colonne de gauche, juste sous la galerie
  (place vide jusqu'ici) ; sur mobile, juste après le bloc d'achat (bouton,
  prix, Alma, avis, moyens de paiement). Le bloc Moast n'est rendu qu'une fois.
  Script : `video/emplacement-videos.sh`.
- `templates/product.pack-ultime.json` : `videos_packs` = `ult`,
  `videos_place` = `galerie`, titre « L'Offre de Noël en vidéo ».
- Rien ne s'affiche tant que des vidéos ne sont pas associées au produit dans
  Moast (métachamp `moast.schema`).
- `video/offre-de-noel-moast.mp4` (1080 × 1920, 24 s, sans son) et sa
  couverture : vidéo dédiée à importer dans Moast. `video/fabrication-video.py`
  la régénère (photos du pack, de la W503 et de la WIS305 ; prix dès 399,90 €
  écrit dans la vidéo).
