# Pack Sécurité Intégrale sur l'accueil (10/12/2026)

Copie de thème : « Sécurité Intégrale accueil 10122026 (Claude) »
(`gid://shopify/OnlineStoreTheme/211259097428`), faite depuis le thème en ligne
« Configurateur Noël accueil 04122026 (Claude) ».

## Pourquoi

- Depuis le 1er décembre, l'Offre de Noël fait 12 des 27 packs vendus ; le
  Pack Sécurité Intégrale (2e pack du Black Friday avec 13 commandes) est tombé
  à 3 : moins visible, et message « caméra W512MW expédiée séparément » jusqu'au
  07/12. La W512MW, le WDS502Z et le WDG501 sont de nouveau en stock.
- Choix du dirigeant : le mettre en avant sous l'Offre de Noël (sans la
  remplacer) et appuyer sur la disponibilité immédiate.

## Fichiers

- `sections/pack-vedette.liquid` (nouveau, « Pack mis en avant ») : pastille,
  titre, image de la variante, 3 atouts (icônes soleil, rotation, maison),
  choix de la centrale (une option par variante : prix, prix barré du
  métachamp `custom.prix_reference`, économie en euros, image et liens mis à
  jour), bouton vers la fiche avec la variante choisie, ligne d'expédition,
  garanties, encadré « Lequel choisir ? » vers l'Offre de Noël, mention du prix
  barré. Sur mobile, le paragraphe d'introduction est masqué (les atouts le
  reprennent). Date de fin facultative.
- `snippets/dw-expedition.liquid` (nouveau) : « En stock » et délai calculé à
  l'heure de Paris (« commandez dans 1 h 25, expédié aujourd'hui » avant midi
  un jour ouvré, sinon « expédié demain » ou « expédié lundi 14 décembre »),
  jours fériés 25/12 et 01/01 ; ligne « Livré avant Noël : commandez avant le
  vendredi 18 décembre à midi », masquée seule après cette date. Rien n'est
  affiché si le produit est épuisé.
- `snippets/noel-offre.liquid` : une ligne ajoutée avant les garanties,
  `{% render 'dw-expedition', produit: no_p, ton: 'sombre' %}` (bloc Offre de
  Noël de l'accueil et de la page Offres du moment).
- `templates/index.json` : section `pv_psi` (réglages dans
  `reglages-accueil.json`) placée en 3e position, après l'encart du
  configurateur (`bf_w503`).

## Contrôle de l'aperçu (10/12, après midi)

- Ordre : Offre de Noël, encart configurateur, Pack Sécurité Intégrale, hero.
  Mobile : section à 1 851 px (prix à 2 798 px) ; ordinateur : à 1 507 px.
- Choix Touch XL : 519,90 € au lieu de 591,52 € (économie 71,62 €), image
  Touch XL, lien `?variant=58044694462804`.
- Ligne d'expédition : « En stock · expédié demain » + « Livré avant Noël… »
  sur le Pack Sécurité Intégrale et l'Offre de Noël.
- Aucune erreur JavaScript ni Liquid, pas de défilement horizontal ; fiches
  produit inchangées.

## À valider par le dirigeant avant publication

- La date limite « livré avant Noël » (vendredi 18 décembre à midi), choisie
  d'après les délais du site (expédition le jour même avant midi, 48 h en
  Colissimo, 2 à 3 jours en point relais). Elle se change dans
  `snippets/dw-expedition.liquid` (`noel_fin`, `noel_texte`).
