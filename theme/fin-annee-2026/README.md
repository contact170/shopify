# Accueil de fin d'année (préparé le 23/12/2026 pour le 24/12)

Copie de thème : **« Fin d'année sobre 24122026 (Claude) »**
(`gid://shopify/OnlineStoreTheme/212357579092`), faite à partir du thème en ligne
« Guide Vigilia complements 22122026 (Claude) » (212216447316). Non publiée : c'est le
propriétaire qui la publie.

Aperçu : https://daewoo-security.fr/?preview_theme_id=212357579092

## Demande

Dernière semaine de ventes : remettre en avant le Pack Sécurité Intégrale, garder le Pack
Ultime dans une version plus sobre, remercier les clients, garder un peu de décoration de
Noël sans plus, et dire que les produits sont en stock, que la boutique reste ouverte entre
Noël et le Jour de l'An et que les livraisons continuent. L'offre de 5 % du configurateur
sera sûrement prolongée jusqu'au 31/12 à minuit.

## Accueil, dans l'ordre

1. **Merci de fin d'année** (nouvelle section `sections/merci-accueil.liquid`) : fond blanc,
   petite guirlande, « Merci de nous avoir fait confiance en 2026 », vœux de l'équipe et 3
   points : En stock, Ouvert pendant les fêtes, Livraisons assurées (expédition sous 24 h
   ouvrées, hors 25/12 et 01/01). Sur mobile, les 3 points passent en 3 colonnes (titres seuls).
   Disparaît seule le 02/01/2027 à 0 h (vérifié aussi côté navigateur).
2. **Pack Sécurité Intégrale** (`pv_psi`, inchangé sauf l'encart de comparaison, qui renvoie
   maintenant au « Pack Ultime »).
3. **Pack Ultime** (`noel_offre`, section `noel-accueil`) en version sobre : plus de neige, de
   guirlande ni de nœud ; pastille, titre et bouton bleu et blanc ; étiquette « −33 % Prix
   pack » ; haut de la photo rogné pour masquer le bandeau « Offre de Noël » imprimé sur les
   photos du produit ; mention du prix barré (prix du même équipement au configurateur).
4. **Encart configurateur** (`bf_w503`) : palette « Fin d'année » (sans rouge), libellé
   « Fin d'année · Configurateur », textes et conditions **jusqu'au jeudi 31 décembre 2026
   23h59**, fin automatique à cette date.
5. Puis l'accueil habituel (`dwh_hero`, etc.).

Titre principal (H1) : celui de `dwh_hero` (« L'alarme maison sans abonnement… »), seul H1 de
la page (`titre_h2_jusqu` vidé ; `titre_h1_jusqu` du bloc Ultime vidé).

Bandeau du haut (`psi_bandeau`) : message 1 « En stock · Ouvert pendant les fêtes : expédition
sous 24 h ouvrées, même entre Noël et le Jour de l'An », lien vers /pages/pack-alarmes, sans
date de fin (pas de compte à rebours) ; message 2 « Fin d'année : 5 % de remise en plus… »,
fin le 31/12 23h59.

Réglages exacts : `reglages-accueil.json`.

## Mises à jour du 24/12

- **Haut de page plus festif** (« un peu tristounette ») : la section Merci a maintenant deux
  styles. La copie utilise « Bleu nuit et or » : fond bleu nuit, guirlande lumineuse qui
  scintille, 7 petites étoiles dorées (2 masquées sur mobile), titre en blanc et or, bouton
  doré « Voir nos packs en stock » vers /pages/pack-alarmes. Le style « Clair et sobre » reste
  disponible dans l'éditeur (réglage « Style » de la section).
- **Pack Ultime : offre jusqu'au 31/12** (message simplifié à la demande du propriétaire, sans
  parler de retrait ni de hausse de prix, sans compte à rebours) :
  - accueil et page Offres du moment : encadré doré « L'offre se termine le jeudi 31 décembre.
    Profitez-en ! », masqué automatiquement après la fin (paramètres `urgence` / `fin` / `compte`
    du snippet `noel-offre` ; réglages « Message de fin d'offre », « Fin de l'offre » et « Afficher
    « Plus que N jours » » de la section `noel-accueil`, ce dernier désactivé) ;
  - le bloc Pack Ultime de l'accueil disparaît seul le 01/01/2027 à 0 h (`end_date`) ;
  - fiche produit (en ligne tout de suite) : « L'offre se termine le jeudi 31 décembre 2026 à
    minuit : profitez-en ! Dans la limite des stocks. »
- **Flocons** (« quelques paillettes ou flocons ») : neige légère qui tombe sur le remerciement
  (nouveau réglage « Flocons qui tombent », 14 flocons) et neige du bloc Pack Ultime réactivée ;
  immobiles si l'appareil demande moins d'animations.

## Fichiers existants modifiés dans la copie

- `snippets/noel-offre.liquid` : nouveaux paramètres facultatifs, sans effet s'ils sont absents
  (la page Offres du moment et l'accueil actuel restent identiques) :
  `guirlande` / `noeud` (false : masqués), `sobre` (classe `noel--sobre` : bleu et blanc au lieu
  de l'or et du rouge), `etiquette` (texte sous le pourcentage, défaut « Offre de Noël »),
  `rogner` (classe `noel--rogne` : image en 100/86, calée en bas).
- `sections/noel-accueil.liquid` : réglages « Guirlande en haut », « Nœud rouge sur la photo »,
  « Couleurs sobres », « Texte de l'étiquette sur la photo », « Rogner le haut de la photo »,
  passés au snippet.
- `sections/bf-w503.liquid` : palette « Fin d'année (bleu nuit et or, sans rouge) »
  (`bfc--sobre`, copie de `bfc--noel` avec la pastille dorée au lieu de rouge).
- `snippets/dw-expedition.liquid` : jours fériés 2027 ajoutés à la liste par défaut
  (01/01, 29/03, 01/05, 06/05, 08/05, 17/05, 14/07, 15/08, 01/11, 11/11, 25/12).

Piège rencontré : le thème masque les `div` vides (`div:empty`), d'où
`.mer .mer__guirlande{display:block;}` pour la guirlande (comme `.noel .noel__guirlande`).

## Vérifications (23/12, aperçu, iPhone 13 et 1440 px)

- Ordre des blocs conforme, un seul H1, guirlande visible en haut du remerciement.
- Pack Ultime : sobre, sans neige ni nœud, photo sans « Offre de Noël », 399,90 € au lieu de
  601,60 € (−33 %), « En stock · expédié demain ».
- Encart configurateur visible, « Jusqu'au 31 décembre · Fin dans 8 j 3 h ».
- Bandeau : les deux messages défilent, compte à rebours « Plus que 8 jours » sur le 2e.

## À trancher avant de publier

- **Prolongation des 5 % du configurateur** (accord du propriétaire le 23/12) : Lovable
  modifié le 23/12 (commit `35ceddb`, non publié, le propriétaire publie le 24/12) :
  `CHRISTMAS_END_ISO = "2027-01-01T00:00:00+01:00"`, « 31 décembre à 23h59 » dans les textes,
  tests mis à jour (61 tests réussis, lancés fichier par fichier). Les 4 codes de remise Noël
  utilisés par le configurateur (14,5 % dès 300 €, 19,25 % dès 450 €, 24 % dès 700 €, 28,75 %
  dès 900 €) sont prolongés avec l'accord du propriétaire (24/12) : fin au 31/12/2026 23:00 UTC,
  soit le 01/01/2027 0 h à Paris ; seule la date de fin a changé, ils restent actifs.
- **Fiche Pack Ultime** : description passée au 31/12 le 24/12 ; titre, titre SEO et photos
  disent toujours « Offre de Noël » (non modifiés). Les photos « Offre Ultime » d'avant Noël sont dans
  `theme/offre-ultime-2026/images/`.
- Stock : « Contacteur de porte WDS501 » et « Carte Micro SD Kingston 64 GB » sont à 0 dans
  Shopify (affichés épuisés) alors que tout est en stock d'après le propriétaire.
- En janvier : le remerciement disparaît seul le 02/01 ; le message 1 du bandeau n'a pas de
  date de fin, à changer à la main.

## Fiche Pack Ultime (24/12, après publication de l'accueil)

Le modèle `pack-gamme` n'affiche pas la description du produit : la mention du 31/12 n'était
donc pas visible sur la fiche. Nouvelle copie **« Fiche Pack Ultime 31-12 24122026 (Claude) »**
(`gid://shopify/OnlineStoreTheme/212392018260`), faite depuis le thème en ligne, à publier par
le propriétaire :

- `sections/pack-gamme.liquid` : réglages de section facultatifs « Message de fin d'offre »
  (`offre_texte`) et « Fin du message » (`offre_fin`) ; pastille (style `.psi-compte`, classe
  `.pk-offre`) en tête de la zone d'achat, masquée à la date de fin (côté serveur et
  navigateur). Vides par défaut : aucun effet sur les autres packs.
- `templates/product.pack-ultime.json` : « <strong>L'offre se termine le jeudi 31 décembre.</strong>
  Profitez-en ! », fin le 2027-01-01T00:00:00+01:00.

Vérifié en aperçu (1440 px et iPhone 13) : pastille sous le titre sur ordinateur, au-dessus du
choix de la centrale sur mobile ; absente de la fiche Sécurité Intégrale ; aucune erreur.
