# Black Friday 2026 : note de reprise

Opération Black Friday de daewoo-security.fr, du vendredi 13 novembre à 16h au
lundi 30 novembre 2026 à 23h59. Cette note décrit ce qui est prêt, le
fonctionnement des bons d'achat et la liste du lancement. État au 11/11/2026.

## Thème

- Copie non publiée du thème en ligne : « Black Friday 12112026 (Claude) »,
  `gid://shopify/OnlineStoreTheme/208484335956`.
  Aperçu : https://daewoo-security.fr/?preview_theme_id=208484335956
- La publication d'un thème est bloquée pour Claude : le dirigeant clique sur
  « Publier » dans l'admin.
- Copie des fichiers créés ou modifiés : dossier `theme/black-friday-2026/`
  (identique au thème au 11/11, sommes MD5 vérifiées).

| Fichier | Rôle |
|---|---|
| `sections/bf-home.liquid` (nouveau) | Bloc Black Friday en tête de l'accueil : titre, compte à rebours, ticket « Jusqu'à 70 € », cartes d'offres (blocs « Offre »). Disparaît seul après la date de fin. |
| `sections/gamme-home.liquid` (modifié) | Options « Habillage Black Friday », « Avantage sous le prix » et « Pastille sur chaque pack », réglage « Bon » par pack (le texte `[bon]` est remplacé par le montant du pack choisi), ancre `#packs-2026`. Vides ou décochées : rendu habituel. |
| `sections/header-group.json` | Bandeau `psi_bandeau` réglé en Black Friday (« jusqu'à 70 € offerts »), lien `/collections/black-friday`, fin le 30/11. |
| `templates/index.json` | Section `bf_home` ajoutée en premier, gamme en habillage Black Friday avec le montant du bon sur chaque pack. |
| `sections/bf-collection.liquid` + `templates/collection.black-friday.json` (nouveaux) | Page de la collection Black Friday : en-tête noir et jaune, grille des packs avec le montant du bon de chacun (listes `bon1_products` à `bon3_products`), étapes du bon, réassurance, conditions. |
| `sections/bf-pack-bon.liquid` (nouveau) | Bandeau noir en haut des fiches des 6 nouveaux packs : « Bon de X € offert pour votre prochaine commande, envoyé par e-mail le 15 décembre ». Montant lu dans l'étiquette du pack. Disparaît seul après le 30/11 à 23h59. |
| `templates/product.pack-gamme.json` | Section `bf_bon` (bandeau ci-dessus) ajoutée avant la fiche. Les 4 blocs de centrales ne changent pas. |
| `sections/pack-gamme.liquid` (modifié, voir `pack-gamme-vbf.diff`) | Code de pack `vbf` (étiquette `pack-vbf`) pour le Pack Vigilia Sécurité Renforcée, FAQ adaptée (2 centrales, prix barré estimé). |
| `templates/product.pack-vigilia-bf.json` (nouveau) | Fiche du Vigilia : 2 centrales (option « WiFi uniquement » / « WiFi & GSM »). Pas de bandeau de bon : ce pack n'y donne pas droit. |
| `templates/product.pg-vbf.json` | Modèle de test uniquement. Suppression bloquée pour Claude : à effacer dans « Modifier le code ». |
| `assets/bf-tmp-index.json`, `assets/bf-tmp-header-group.json` | Fichiers temporaires sans effet, à effacer dans « Modifier le code ». |

Les fichiers JSON du thème ne passent pas par `themeFilesUpsert` en mode URL
(le travail se termine sans rien écrire). Méthode qui marche : les envoyer en
`TEXT`, ou comme fichier `assets/…` puis `themeFilesCopy` vers leur place.
Shopify ajoute ensuite un en-tête de commentaire et remet en forme le JSON :
la somme MD5 change, pas le contenu.

## Produits et collection

| Produit | Réf. | Prix TTC | Prix barré | État |
|---|---|---|---|---|
| Pack Alarme Touch XL – Série précédente | AM3022601-002 | 369,90 € | 619,60 € (valeur achat séparé : kit AM302 299,90 + IP506P 69,90 + W503 119,90 + WOS305S 129,90) | Brouillon, fiche refaite (modèle `pack-touch-2`, métachamps) |
| Pack Alarme Vigilia Sécurité Renforcée | VIG2601-002 / VIG+2601-002 | 389,90 € / 439,90 € (baissé de 10 € le 13/11, contre 399,90 / 449,90 au lancement) | 520,40 € / 525,80 € (métachamp `prix_reference`) | Brouillon, modèle `pack-vigilia-bf`, visuels refaits (textes alternatifs et noms de fichiers optimisés) |

- Prix barré du Vigilia : estimation prudente du prix configurateur, égale au
  prix de référence du Panorama Vigilia (588,20 / 593,60) moins le prix public
  d'un contacteur WDV301 et d'une télécommande WRC305 (67,80 €). Le vrai prix
  configurateur est au moins égal. L'ancien prix barré Shopify (624,20 / 674,20)
  a été retiré : il dépassait celui du Panorama, pack plus complet.
- Collection « Black Friday » `/collections/black-friday`
  (`gid://shopify/Collection/735299436884`), modèle `black-friday`, publiée
  sur la boutique en ligne le 10/11. Elle contient les 6 nouveaux packs et les
  2 packs ci-dessus.
- Une ancienne redirection `/collections/black-friday` → configurateur existe
  toujours. Elle ne s'applique que si la collection est dépubliée : on la garde
  comme repli après l'opération.

## Bons d'achat (décidé le 11/11)

Un bon pour la prochaine commande, selon le pack acheté entre le 13 et le
30 novembre 2026 :

| Bon | Packs | Étiquette du pack |
|---|---|---|
| 30 € | Essentiel | `pack-ess` |
| 50 € | Sécurité Intégrale, Vision Duo, Panorama | `pack-psi`, `pack-vdu`, `pack-pan` |
| 70 € | Vision Duo Solaire, Panorama Duo | `pack-vds`, `pack-pdu` |

Le Touch XL Série précédente et le Vigilia Sécurité Renforcée ne donnent pas
droit au bon (prix déjà remisés). Les commandes passées via le configurateur
non plus (décision du 16/11 : elles ont déjà la remise du configurateur et les
7 % Black Friday).

Liste des commandes éligibles : `docs/bons-black-friday-2026-liste.md`
(15 bons, 730 € au 20/11 14h ; étiquettes posées dans Shopify).

Règles décidées le 13/11 :
- **un bon par pack acheté** (2 packs = 2 bons, montants cumulés selon les
  packs) ;
- **un seul code par commande** : le bon ne se cumule ni avec un autre code
  ni avec un deuxième bon ;
- **commandes par téléphone ou sur devis éligibles** dès qu'elles contiennent
  un pack éligible (la liste quotidienne couvre donc tous les canaux de vente,
  y compris les commandes créées depuis l'admin).

Fonctionnement :

- Le site annonce un envoi par e-mail **le 15 décembre**, après le délai de
  rétractation. Les commandes annulées ou retournées sont exclues.
- Gestion **manuelle** : chaque jour, Claude prépare la liste des commandes
  éligibles de la veille. Le 15 décembre, un code unique par commande est créé
  et l'e-mail est envoyé par le dirigeant.
- La liste reste dans Shopify : étiquettes de commande `bon-bf-30`,
  `bon-bf-50`, `bon-bf-70` (ajout par Claude sur accord du dirigeant). Les
  récapitulatifs ne contiennent que des numéros de commande, des packs et des
  montants, jamais de nom, d'e-mail ni d'adresse.
- Le 15 décembre, avant l'envoi : écarter les commandes remboursées, annulées
  ou en cours de retour, et celles livrées depuis moins de 14 jours (délai de
  rétractation pas encore écoulé).

Conditions du bon (décidées le 11/11) : valable jusqu'au **31 mars 2027
inclus**, **sans minimum d'achat**, utilisable en une seule fois. Elles
figurent dans le ticket de l'accueil, l'étape 3 de la page Black Friday et les
mentions en bas de ces deux pages.

Choix du dirigeant : la communication Black Friday ne parle jamais du délai de
rétractation (accueil, page Black Friday, bandeau, fiches). La date du
15 décembre est donnée sans justification. Seule la FAQ habituelle de
l'accueil (question « Livraison, retour et remboursement ») le cite, comme
avant l'opération.

## Offre du configurateur (Lovable), à coordonner

Le configurateur (projet Lovable « Configurateur Site Daewoo Security ») a sa
propre offre : caméra W503 offerte dès 600 € net, du vendredi 13 novembre 16h
au lundi 16 novembre 9h30. Elle repose sur 5 codes Shopify : `W503OFFERTE`,
`W503OFFERTE10`, `W503OFFERTE15`, `W503OFFERTE20`, `W503OFFERTE25`.

Point d'attention relevé le 11/11 : ces codes retirent 89,93 à 119,90 € sur
toute commande d'au moins 600 €, que la W503 soit dans le panier ou non, et se
cumulent avec les autres réductions. Un client qui connaît le code peut donc
l'utiliser sur un pack Black Friday de 600 € ou plus (Panorama Touch XL,
Vision Duo Solaire, Panorama Duo) sans prendre la caméra, et recevoir en plus
son bon de 70 €. Limites : une utilisation par client, 4 jours.

Décision du 12/11 : l'offre W503 est **réservée au configurateur**. Le site
Black Friday n'en parle pas et n'ajoute pas de caméra au panier. Dans le
configurateur, la caméra est ajoutée automatiquement dès 600 € net, avec le
code du palier (`W503OFFERTE` ou `W503OFFERTE` + 10/15/20/25). Correction des
codes demandée à Lovable : n'avoir d'effet que si la W503 est dans le panier,
sans changer le palier de remise. Contrôle quotidien : signaler toute commande
avec un code W503 sans caméra W503.

Annonce sur l'accueil (13/11) : section à part « Black Friday · W503 »
(`sections/bf-w503.liquid`), placée juste au-dessus du configurateur
(« Aucun pack ne vous correspond ? »), et non plus dans le bloc Black Friday.
Visible du vendredi 13 novembre 16h au lundi 16 novembre 9h30, puis disparaît
seule. Avant 16h, ajouter `&bf_test=1` à l'adresse de l'aperçu pour la voir.
Sur mobile, version compacte (sans le paragraphe d'explication).

Bloc Black Friday de l'accueil sur mobile (13/11) : titre « BLACK FRIDAY » sur
une ligne, et texte court dans le ticket (réglage « Conditions, version courte
sur mobile »). Le texte complet reste affiché sur ordinateur.

Le thème Black Friday garde le même code d'intégration du configurateur que le
thème en ligne (fichiers `layout/theme.liquid`, `snippets/custom.liquid`
identiques) : la publication du thème ne coupe rien.

## Offre « −7 % en plus » du configurateur (16 au 20 novembre)

Lancée par le dirigeant le lundi 16 novembre à 17h, jusqu'au vendredi
20 novembre 2026 à 14h. Dans le configurateur, 7 % de remise s'ajoutent à la
remise palier : code `BLACKFRIDAY7` (remise de commande de 7 %, une fois par
client, cumulable), envoyé automatiquement par le configurateur avec les
remises automatiques `CONFIGURATEUR10/15/20/25` (remises produit cumulables
avec les remises de commande, vérifié le 16/11). Les 7 % s'appliquent donc sur
le prix après remise palier. Le code n'est affiché nulle part.

| Montant d'achat | Remise configurateur | Remise totale |
|---|---|---|
| dès 300 € | 10 % | 16,3 % |
| dès 450 € | 15 % | 21 % |
| dès 700 € | 20 % | 25,6 % |
| dès 900 € | 25 % | 30,3 % |

Mise en avant sur le site, dans la copie « Configurateur -7% 16112026
(Claude) » (`gid://shopify/OnlineStoreTheme/209106534740`), faite à partir du
thème en ligne « Corrections audit S46 14112026 (Claude) » :

- **Bandeau défilant** (`sections/psi-bandeau.liquid`) : nouveau « second
  message » en alternance avec le message Black Friday, avec sa pastille, son
  lien (`/pages/configurateur_2`) et ses dates. Il passe en premier et
  disparaît seul le 20/11 à 14h ; le message Black Friday reste jusqu'au 30/11.
  Les valeurs du second message sont les valeurs par défaut de la section
  (pas de modification de `sections/header-group.json`).
- **Encart de l'accueil** (`sections/bf-w503.liquid`, au-dessus du
  configurateur « Aucun pack ne vous correspond ? ») : l'encart W503, terminé,
  devient l'encart « Black Friday · Config » (sceau −7 %, 4 paliers calculés,
  échéance, temps restant, bouton « Composer mon alarme »). Le nom du fichier
  est gardé pour ne pas toucher à `templates/index.json`. Disparaît seul le
  20/11 à 14h. Sur mobile, les 4 paliers tiennent sur une ligne.
- `sections/bf-config.liquid` : fichier intermédiaire inutilisé, resté dans la
  copie (suppression bloquée pour Claude) ; à effacer dans « Modifier le code ».

Aperçus : `docs/apercus/bf-configurateur-7-*.png`,
`docs/apercus/bf-bandeau-defilant-7-ordi.png`.

Le thème à republier après le 30/11 reste « Avis Google accueil 09112026
(Claude) ».

Publié par le dirigeant le 16/11 vers 17h30 ; contrôle en ligne fait (accueil,
page Black Friday, fiche Sécurité Intégrale, configurateur, panier, sur
ordinateur et mobile) : bandeau à 2 messages, encart visible, pas d'erreur.

Point d'attention relevé le 16/11 (simulation de panier dans Shopify, sans
commande) :
- panier du configurateur à 469,60 € : remise palier 15 % (70,42 €) puis 7 %
  (27,94 €), total 371,24 €, soit −21 % : conforme ;
- Pack Panorama (529,90 €) avec le code `BLACKFRIDAY7` : 492,81 €. Le code
  marche donc hors configurateur (remise de commande sur tous les articles),
  et ce pack donne en plus le bon de 50 €. Aucune commande avec ce code au
  16/11 au soir.
- La remise `BLACKFRIDAY7` date de juillet (13 utilisations passées) et n'est
  utilisable qu'une fois par client : les clients de l'offre de juillet ne
  peuvent pas l'utiliser de nouveau.
- La collection `accessoires-configurateurs` ne contient que les produits
  « Configurateur | … » (références en C) : c'est la cible possible pour
  réserver les 7 % au configurateur.

Correction décidée le 16/11 (accord du dirigeant) :
- Le forfait Shopify ne permet pas de cumuler deux remises produit sur une même
  ligne (`productDiscountsWithTagsOnSameCartLine` refusé) : un code « 7 % sur
  les produits du configurateur » ne s'ajouterait pas au palier.
- Solution retenue : **un code par palier**, qui contient déjà la remise
  totale, limité à la collection `accessoires-configurateurs`, avec le même
  seuil que le palier, une fois par client, du 16/11 17h40 au 20/11 14h. Sur
  chaque ligne, Shopify garde la meilleure remise produit : le code remplace la
  remise automatique du palier.

| Palier | Code | Taux | Seuil | Remise Shopify |
|---|---|---|---|---|
| 10 % | `CFG16-ZCR5D3` | 16,3 % | 300 € | `DiscountCodeNode/2370678391124` |
| 15 % | `CFG21-FPSTYR` | 20,95 % | 450 € | `DiscountCodeNode/2370678292820` |
| 20 % | `CFG26-LTMSSF` | 25,6 % | 700 € | `DiscountCodeNode/2370678423892` |
| 25 % | `CFG30-E7SH8D` | 30,25 % | 900 € | `DiscountCodeNode/2370678456660` |

- Simulations (sans commande) : 339,70 € → 284,34 € ; 469,60 € → 371,25 € ;
  749,50 € → 557,65 € ; 909,40 € → 634,36 €. Code à 30 % sur un panier de
  469,60 € : refusé (le palier automatique de 15 % reste). Code sur le Pack
  Panorama, seul ou avec un article du configurateur : refusé.
- Shopify arrondit la remise au centime inférieur, article par article. Le
  configurateur doit faire le même calcul pour afficher le même total.
- Fait le 16/11 vers 18h : Lovable envoie le code du palier (commit
  `522c70f`, publication relancée par Claude), puis `BLACKFRIDAY7` a été
  désactivé (`DiscountCodeNode/2345005154644`, fin 17h01 UTC). Contrôle :
  `BLACKFRIDAY7` ne donne plus rien, ni sur un pack ni dans le configurateur ;
  `CFG21-FPSTYR` donne 371,25 € sur le panier de contrôle.
- Reste dans Lovable : le prix du bouton « Commander mon alarme » en haut de
  la recommandation (`RecoCompactHero.tsx`) et l'avantage estimé pendant le
  questionnaire (`LiveValuePanel.tsx`) calculent encore 7 % sur tout le panier,
  cartes SIM comprises. Message de correction : `docs/lovable-codes-paliers-black-friday.md`.
- Canon à fumée et recharge (F502WC, F502RC) : ils étaient dans la
  collection remisée (étiquette `Configurateur`, et sélection manuelle pour le
  canon) alors que le configurateur les exclut de la remise. Le 16/11, à la
  demande du dirigeant, ils ont été ajoutés aux exclusions de la collection
  `accessoires-configurateurs` (73 → 71 produits ; étiquettes inchangées).
  Contrôle : panier Vigilia + W512MW + WOS305S + canon + recharge avec
  `CFG16-ZCR5D3` → remise de 70,03 € sur les 3 articles du configurateur,
  canon et recharge au prix plein. Ni les paliers ni les codes CFG ne les
  remisent plus. Les cartes SIM et les prises connectées envoyées par le
  configurateur (références sans C) n'étaient déjà pas remisées.
- Le configurateur continue de proposer le canon à fumée et sa recharge
  (suggestions et recherche), à la demande du dirigeant, avec une pastille
  « Hors remise » (texte d'aide : non concerné par la remise du configurateur
  ni par les −7 %, non compté pour les paliers) sur tous les articles hors
  remise, dans les suggestions, la recherche et les lignes du devis. Texte du
  canon et de la recharge complété par « Prix fixe, hors remise du
  configurateur. » (Lovable, commit `b90889e`, 2,6 crédits).
- Lovable, commit `876a4de` : le prix du bouton « Commander mon alarme » et
  l'avantage estimé du questionnaire sont calculés comme les codes CFG
  (articles remisés uniquement).
- Les deux commits relus par Claude (affichage seulement, aucun calcul de
  prix modifié hors ces deux affichages), puis publication lancée le 16/11
  vers 18h15.

## Lancement : fait le vendredi 13 novembre vers 12h45

Thème « Black Friday 12112026 (Claude) » publié par le dirigeant. Ensuite :
AM3022601-002 et VIG2601-002 passés en « Actif » (publiés sur les 6 canaux,
Lovable compris) ; « Offres du moment » renommé « Black Friday » vers
`/collections/black-friday` dans `menu-pc-2` et `menu-mobile` (sous-menus
conservés). Vérifié en ligne : accueil (mobile et ordinateur), page Black Friday
(8 packs), fiches des 2 packs Black Friday et du Panorama Duo, sans erreur.
Thème à republier après l'opération : « Avis Google accueil 09112026 (Claude) »
(ancien thème en ligne). Codes W503 actifs depuis 12h15, encart W503 aligné.

## Liste de lancement (pour mémoire)

1. Le dirigeant publie le thème « Black Friday 12112026 (Claude) ».
2. Passer AM3022601-002 et VIG2601-002 en « Actif ». Ils sont déjà publiés
   sur la boutique en ligne depuis le 10/11 et rangés dans la collection Black
   Friday, mais restent invisibles partout (même dans l'aperçu du thème) tant
   qu'ils sont en brouillon.
3. Renommer « Offres du moment » en « Black Friday » et le faire pointer vers
   `/collections/black-friday`, dans les menus `menu-pc-2` et `menu-mobile`
   (les menus ne dépendent pas du thème : changement immédiat).
4. Vérifier l'accueil, la collection, les fiches et le panier sur mobile.
5. À partir du 14/11 : liste quotidienne des commandes éligibles au bon.

Après le 30/11 : republier le thème habituel, remettre le menu « Offres du
moment », dépublier la collection et repasser les deux packs en brouillon si
besoin. Le 15/12 : créer les codes et envoyer les e-mails.

## Point du 17/11 (décisions du dirigeant)

- Le bon de 30/50/70 € continue pour le moment (fin prévue le 30/11) ; décision
  vendredi 20/11 selon les ventes : il pourrait être remplacé par une réduction.
- Les 7 % du configurateur s'arrêtent le vendredi 20/11 à 14h ; une autre
  opération les remplacera (à définir).
- Fiche Notion de Franck corrigée le 17/11 (elle annonçait par erreur la fin
  du bon le 16/11 au soir et la fin des 7 % à midi).

## Prolongation des 7 % (20/11)

- Décision du dirigeant le 20/11 vers 11h30 : les 7 % du configurateur sont
  prolongés jusqu'au mardi 24/11 10h (« Prolongation exceptionnelle » affichée
  à partir de 14h). Lovable fait le bandeau du configurateur.
- Les 4 codes CFG prolongés par Claude jusqu'au 2026-11-24T09:00:00Z (10h
  Paris), vérifiés actifs. Lovable ne voit pas ces codes dans son accès Shopify.
- Fiche Notion de Franck passée à mardi 10h. Persona : dans le bloc Black
  Friday, « jusqu'au 20/11 14h » devient « jusqu'au 24/11 10h » (même longueur).
- Accueil (bandeau déroulant et encart) : copie « Prolongation -7% 20112026
  (Claude) » (`gid://shopify/OnlineStoreTheme/209515446612`), faite à partir du
  thème en ligne « Bon produit dans les vidéos 19112026 (Claude) » après
  suppression d'anciens thèmes par le dirigeant (limite de 20 thèmes). Seules
  les valeurs par défaut de `sections/bf-w503.liquid` et
  `sections/psi-bandeau.liquid` changent : fin mardi 24/11 10h, pastille
  « Prolongation exceptionnelle », échéance « Jusqu'à mardi 10h », conditions
  mises à jour (hors remise, pas de bon pour le configurateur). Aperçu vérifié
  sur ordinateur et mobile. À publier par le dirigeant à 14h.
- Le thème non publié « Franck fiche produit 19112026 (Claude) » garde
  l'ancienne fin (vendredi 14h) : y reporter ces 2 fichiers avant de le publier.
- 20/11 vers 14h15 : le dirigeant a déplacé l'encart « Black Friday · Config »
  dans l'éditeur du thème en ligne, juste après les avis Google (ordre :
  bf_home, dwh_hero, gamme_offre, avis_google, bf_w503, dwh_packs…). Vérifié en
  ligne. La copie de `templates/index.json` du dépôt n'a pas cet ordre.

## Équipements à prix Black Friday et encart configurateur sur la page BF (20/11)

Demande du dirigeant le 20/11 vers 14h20 : DB502W à −35 %, W503 à −30 % (offre
« 2e à −50 % » retirée provisoirement), NutriVision à −30 %, et un encart
configurateur sur la page Black Friday.

- **Prix (Shopify, en ligne dès le 20/11 vers 15h)**, prix barré = ancien prix,
  inchangé sur les 30 derniers jours (contrôlé sur les commandes web et Amazon
  du 21/10 au 20/11 ; pas de vente NutriVision sur la période) :

  | Produit | Variante | Prix | Barré | Remise |
  | --- | --- | --- | --- | --- |
  | Visiophone DB502W | 46917546967380 | 83,90 € | 129,90 € | −35,4 % |
  | Caméra W503 | 52524198396244 | 83,90 € | 119,90 € | −30,0 % |
  | NutriVision 501C | 40464497016985 | 111,90 € | 159,90 € | −30,0 % |

  Les produits « Configurateur | … » (W503C, DB502WC) ne changent pas.
  **À remettre après le 30/11** : 129,90 / 119,90 / 159,90 € et prix barré vide.
- **Collection `black-friday`** : les 3 produits ajoutés (11 offres) ;
  description mise à jour.
- **Thème** : copie « Promos produits BF 20112026 (Claude) »
  (`gid://shopify/OnlineStoreTheme/209531732308`), faite depuis le thème en
  ligne « Prolongation -7% 20112026 (Claude) ».
  - `sections/bf-collection.liquid` : encart configurateur (−7 % en plus,
    paliers, compte à rebours, bouton) entre l'en-tête et la liste, classes
    `bfc__cfg-…`, disparaît seul après le 24/11 10h ; badge « −X % » (arrondi à
    l'inférieur) pour la liste « Produits remisés ».
  - `templates/collection.black-friday.json` : les 3 produits remisés, texte
    d'en-tête (« jusqu'à −35 % ») et mention légale (prix barré = prix le plus
    bas des 30 jours précédents, du 20 au 30/11).
  - `sections/product-w503-landing.liquid` : réglage « Afficher l'offre -50 %
    sur la 2e caméra » (décoché par défaut) qui masque le bloc Pack Duo et les
    sélecteurs 1/2 caméras. À recocher dans l'éditeur quand l'offre reprend.
  - Aperçu vérifié sur ordinateur et mobile.
- **Thème publié** par le dirigeant le 20/11 vers 16h30 (Paris).
- **Remise automatique « W503 – La 2ème à -50% »** (2340706910548) :
  désactivée par Claude juste après la publication (fin 2026-11-20T15:30:43Z).
  La réactiver après le Black Friday si l'offre reprend (et recocher la case
  dans la fiche W503).
- **Contrôle en ligne (20/11)** : page BF avec encart et 11 offres (badges
  −35/−30 %), fiche W503 sans Pack Duo, prix barrés DB502W et NutriVision,
  accueil (encart et bandeau −7 %) ; panier simulé 2 × W503 + DB502W +
  NutriVision = 363,60 €, aucune remise « 2e à −50 % ».
- **Vidéos Moast (contrôle du 20/11)** : visibles et lisibles (lecteur avec le
  nouveau prix) sur W503, W503SP, W512MW, IP506P, EP506, DB502W, sirène WOS305S,
  SPW503, centrale Touch, packs gamme 2026, packs Touch (dont Touch XL BF),
  starters Touch et Élite, packs Élite, collections Touch et Vigilia.
  Bloc présent mais aucune vidéo associée dans Moast : NutriVision, canon
  F502W, centrale Touch XL, sonnette SB501, panneau SPW502.
  Aucune vidéo (déjà le cas avant le Black Friday, bloc dans la section
  « main-product » désactivée) : packs Vigilia (vig501 à vig507, offres
  Vigilia, Vigilia BF), starter Vigilia, prise SP502F.
- **Franck** : fiche Notion mise à jour (partie 4 bis : prix, liens, offre
  « 2e W503 à −50 % » suspendue, W512MW inchangée).
- **Reporté à la semaine du 23/11 (décision du dirigeant)** : ajouter les
  vidéos Moast sur les pages Vigilia (vig501 à vig507, offres Vigilia, Vigilia
  BF, starter Vigilia) et sur la prise SP502F, sous le bouton d'achat comme
  sur les packs Élite, dans une copie du thème. Vérifier en même temps les
  vidéos associées à ces produits dans Moast, et en associer à NutriVision,
  canon F502W, centrale Touch XL, sonnette SB501 et panneau SPW502.

## Questions Franck sur les fiches packs (20/11)

Décision du dirigeant le 20/11 : deux questions sous le bouton d'achat des
8 packs de l'offre, adaptées à chaque pack (différence entre packs,
installation des caméras, intérêt de la carte SIM). Un clic ouvre Franck dans un
panneau latéral avec la question déjà envoyée (reprise de la maquette du 19/11,
thème « Franck fiche produit 19112026 (Claude) », qui ne doit plus être publié
tel quel).

- **Métachamps produit** créés : « Franck – question 1 » et « Franck – question 2 »
  (`custom.franck_question_1` et `_2`, texte d'une ligne). Le bloc ne
  s'affiche que sur les produits qui ont une question 1.

  | Pack | Question 1 | Question 2 |
  | --- | --- | --- |
  | Essentiel | Quelle différence avec le Pack Sécurité Intégrale ? | À quoi sert la carte SIM avec ce pack ? |
  | Sécurité Intégrale | Quelle différence avec le Pack Panorama ? | Comment installer la caméra extérieure solaire ? |
  | Vision Duo | Quelle différence avec le Pack Vision Duo Solaire ? | Comment installer les 2 caméras extérieures ? |
  | Panorama | Quelle différence avec le Pack Sécurité Intégrale ? | Où et comment installer la caméra rotative ? |
  | Vision Duo Solaire | Quelle différence avec le Pack Vision Duo ? | Comment installer les caméras et leurs panneaux solaires ? |
  | Panorama Duo | Quelle différence avec le Pack Panorama ? | À quoi sert la carte SIM avec ce pack ? |
  | Vigilia Sécurité Renforcée (BF) | Quelle différence avec le Pack Sécurité Intégrale ? | Wi-Fi ou Wi-Fi + 4G : à quoi sert la carte SIM ? |
  | Touch XL série précédente (BF) | Quelle différence avec les nouveaux packs ? | Comment installer les caméras de ce pack ? |

  Le message envoyé à Franck est précédé de « À propos du produit « nom du
  pack » : ».
- **Thème** : copie « Franck packs BF 20112026 (Claude) »
  (`gid://shopify/OnlineStoreTheme/209544773972`), faite depuis le thème en
  ligne « Promos produits BF 20112026 (Claude) ».
  - `snippets/dw-franck-panneau.liquid` : identique à la maquette du 19/11.
  - `snippets/dw-franck-questions.liquid` : questions lues dans les métachamps,
    bloc masqué sans question 1 (plus de questions par défaut par gamme).
  - `snippets/dw-dock-offset.liquid` : une ligne ajoutée à la fin qui rend le
    bloc (à retirer pour annuler).
  - `sections/product-touch-landing.liquid` : `data-dwf-ancre` sur le bouton
    d'achat du haut (ligne 332), pour placer les questions sur le Touch XL.
  Copies des 3 snippets dans `theme/franck-packs-2026/snippets/`.
- À surveiller : crédits Chatbase consommés par les clics.

## Contrôle complet avant le week-end (20/11, vers 17h)

- Thème en ligne : « Franck packs BF 20112026 (Claude) ». Le dirigeant a
  supprimé « Franck fiche produit 19112026 (Claude) » et confirmé que le
  configurateur fonctionne.
- 12 pages principales sans erreur Liquid, traduction manquante ni erreur
  JavaScript ; 126 liens internes en 200.
- Panier réel avec les 6 packs, les 2 packs BF, W503, DB502W et NutriVision
  (11 articles, 3 818,90 €) puis page « Paiement - Daewoo Security » ouverte
  (articles et Alma présents) ; panier vidé ensuite.
- Clic sur « Ajouter au panier » validé sur les 8 packs (ordinateur). Le
  navigateur de test a ensuite été bloqué par la protection anti-robots de
  Shopify (429 « Just a moment… »), pas les visiteurs : W503, DB502W et
  NutriVision vérifiés sans navigateur (formulaire d'achat et prix présents),
  clic à faire par le dirigeant.
- Stocks : packs 80 à 100 par centrale ; configurateur bas sur SIM 1 mois (21),
  SIM 1 an Vigilia/Touch (34), WIS305 (49), EXT301 (50) ; DB502W 61.
- Livraison France : Colissimo et point relais gratuits dès 50 €, Chronopost 9,90 €.
- Codes CFG actifs jusqu'au 24/11 10h (25 utilisations) ; panier configurateur
  469,60 € → 371,25 € avec CFG21. Lovable : fin 24/11 10h, mêmes codes.
- Questions Franck présentes en ligne sur les 8 packs, absentes ailleurs.

## Finale Black Friday du configurateur (24 au 30 novembre)

Offre du dirigeant, mise en ligne par Lovable le 24/11 à 11h30 : à chaque
palier, une remise en plus ou, dès 450 €, un cadeau au choix. Les codes ne
sont pas recopiés ici (voir Shopify, Réductions, titres « BF finale … »).

| Palier | Remise en plus | Ou cadeau (minimum du code après remise) |
| --- | --- | --- |
| dès 300 € | +5 %, total 14,5 % (code créé le 24/11) | — |
| dès 450 € | +6 %, total 20,1 % (code créé le 24/11) | 2 WDV301, ou 2 WDS502Z pour Élite (440 €) |
| dès 700 € | +7 %, total 25,6 % (code du palier 700 € prolongé) | W503 (650 €) |
| dès 900 € | +8 %, total 31 % (code créé le 24/11) | W512MW (790 €) |

- 11 codes actifs du 24/11 11h30 au 30/11 23h59. Codes de palier limités à
  la collection `accessoires-configurateurs`, minimum sur le montant avant
  remise. Codes cadeaux : remise de commande égale au prix du cadeau après la
  remise du palier.
- **Minimum des codes cadeaux** : Shopify le vérifie **après** la remise
  automatique du configurateur (testé : refusé sur 709,20 € soit 567,36 € après
  −20 %, accepté sur 789 € soit 631,20 €). Les 450/700/900 € demandés par
  Lovable auraient bloqué des paniers légitimes ; réglés à 440/650/790 €, soit
  les plus petits paniers réels (441,83 / 655,92 / 794,93 € après remise,
  cadeau compris).
- « 1 utilisation par client » retirée sur les 11 codes (des clients du
  week-end avaient déjà utilisé les codes repris).
- Les 2 codes cadeaux du palier 25 % rendus cumulables avec les remises
  automatiques (ils ne l'étaient pas : le client aurait perdu le palier ou le
  cadeau).
- 9 paniers simulés : chaque palier, remise et cadeau, au centime près
  (ex. 469,60 € + 2 WDV301 → 399,18 € ; 909,10 € + W512MW → 681,87 €).
- Fiche Notion de Franck mise à jour (résumé, partie 5, bon, ancienne offre
  W503). Resynchroniser la source dans Chatbase.

### Bandeaux « dernière ligne droite » (24/11)

Copie « Finale BF 24112026 (Claude) » (`gid://shopify/OnlineStoreTheme/209848402260`),
faite depuis le thème en ligne « Franck packs BF 20112026 (Claude) ». À publier
par le dirigeant.

- Accueil : encart « Black Friday · Config » (`sections/bf-w503.liquid`) repris pour
  la Finale : pastille ronde « jusqu'à −8 % ou cadeau », titre « Jusqu'à −8 % en
  plus ou un cadeau sur votre alarme sur mesure », 4 paliers avec remise totale
  et cadeau (−14,5 % / −20,1 % ou 2 contacteurs / −25,6 % ou W503 / −31 % ou
  W512MW), compte à rebours, du 24/11 11h30 au 30/11 23h59. Paliers au format
  « seuil|remise|remise en plus|cadeau », 2 colonnes sur mobile.
- Page Black Friday : même encart (`sections/bf-collection.liquid`, réglages
  `cfg_*` par défaut).
- Bandeau défilant : second message « Dernière ligne droite · Finale Black
  Friday : jusqu'à −8 % en plus ou un cadeau offert » vers le configurateur,
  du 24/11 11h30 au 30/11 23h59, en premier ; pastille du premier message
  « Derniers jours ».
- Pastille rouge de l'accueil et de la page Black Friday : « Dernière ligne
  droite · fin le 30/11 » ; titre du compte à rebours : « Plus que ».
- Aperçu vérifié sur ordinateur et mobile, sans erreur.

### Page Black Friday plus claire et bon thème de départ (24/11)

- **Ne pas publier « Finale BF 24112026 (Claude) »** (`209848402260`) : elle
  vient de « Franck packs BF 20112026 », alors que le thème en ligne depuis le
  22/11 est « Fiche Vigilia mobile 22112026 (Claude) » (`209676763476`, fait
  dans une autre session). La publier retirerait les changements de la fiche
  Vigilia.
- Nouvelle copie faite depuis le thème en ligne : « Finale BF clair 24112026
  (Claude) » (`gid://shopify/OnlineStoreTheme/209851777364`), avec la Finale
  (encarts, bandeau défilant, pastilles) et la page Black Friday éclaircie.
- Page Black Friday : seul l'en-tête reste noir. L'encart du configurateur
  devient une carte crème bordée d'or (texte foncé, paliers sur fond blanc,
  bouton noir, échéance en pastille jaune, surtitre en rouge). Grille sur fond
  gris très clair `#f5f6fa` avec cartes blanches ombrées, liens « Voir l'offre »
  bleu marine, mention du bon en pastille jaune pâle. Étapes du bon et
  réassurance sur fond blanc, coches bleu marine.
- 24/11 vers 15h : « Finale BF clair 24112026 (Claude) » publiée par le
  dirigeant. Contrôle en ligne : 7 pages clés sans erreur Liquid (accueil, page
  BF, 2 packs, W503, configurateur, panier), encarts Finale visibles sur
  l'accueil et la page BF (paliers −14,5 / −20,1 / −25,6 / −31 %, « Fin dans
  6 j 8 h »), bandeau défilant « Dernière ligne droite » puis « Derniers
  jours », questions Franck toujours présentes sur les packs, aucune erreur
  JavaScript, pas de débordement mobile. Paniers simulés inchangés (palier 450 €
  avec contacteurs : 399,18 € ; palier 900 € à −31 % : 627,36 €).

### Accueil plus compact sur mobile (24/11)

- Copie « Accueil mobile compact 24112026 (Claude) »
  (`gid://shopify/OnlineStoreTheme/209883136340`), faite depuis le thème en
  ligne « Finale BF clair 24112026 (Claude) ». À publier par le dirigeant.
- Nouveau snippet `dw-accueil-mobile` (copie dans
  `theme/accueil-mobile-2026/snippets/`), rendu juste avant `</body>` dans
  `layout/theme.liquid`, sur la page d'accueil seulement :
  `{%- if template.name == 'index' -%}{%- render 'dw-accueil-mobile' -%}{%- endif -%}`.
  Tout est sous `@media (max-width:749px)` : rien ne change sur ordinateur.
- Réductions : marges des blocs (64 → 40 px), titres (33 → 28 px), en-tête
  Black Friday (titre, compte à rebours, ticket, cartes du carrousel plus
  étroites), téléphone du bloc d'accueil réduit à 78 %, image de la gamme en
  16/10, images des 2 packs « prêts à poser » ramenées à 190 px (elles étaient
  forcées à 348 px), quiz, configurateur, comparatif d'abonnement, atouts,
  FAQ. Mentions légales en 10,5–11 px.
- Masqués sur mobile : le paragraphe d'introduction de la gamme 2026 (les 4
  puces restent) et la section vide du carrousel d'avis Judge.me (84 px blancs,
  le widget est masqué par Judge.me ; elle réapparaît si le widget s'affiche).
- Mesure (390 px) : page de 14 369 px (17 écrans) → 11 664 px (13,8 écrans),
  encart Finale du configurateur du 5,9e au 4,8e écran. Ordinateur identique
  (10 983 px avant et après). Aucune erreur Liquid, pas de débordement.
- Pour annuler : retirer la ligne de rendu de `layout/theme.liquid`.
- 24/11 en fin d'après-midi : « Accueil mobile compact 24112026 (Claude) »
  publiée par le dirigeant. Contrôle en ligne : accueil mobile 11 681 px
  (13,8 écrans), ordinateur 10 984 px (inchangé), aucune erreur Liquid, pas de
  débordement. Compte à rebours, encart Finale (paliers −14,5 / −20,1 / −25,6 /
  −31 %), bandeau « Dernière ligne droite », quiz (question 1 → 2), barre
  collante et carrousel Black Friday fonctionnent. Page BF, pack Sécurité
  Intégrale (questions Franck présentes), pack Vigilia, W503 (83,90 € au lieu
  de 119,90 €), configurateur et panier : sans erreur, sans le CSS de
  l'accueil. Codes de la Finale actifs jusqu'au 30/11 23h59.

### Rupture de la caméra W512MW (25/11)

- La W512MW est en rupture ; réapprovisionnement entre le 5 et le 10 décembre.
  Tout reste commandable (stock Shopify inchangé, 673 unités affichées) : les
  packs partent tout de suite, les caméras W512MW suivent séparément.
- Thème en ligne le 25/11 au matin : « Panier et fiches BF 25112026 (Claude) »
  (`209894015316`, fait dans une autre session). Copie à publier : « Rupture
  W512MW v2 25112026 (Claude) » (`gid://shopify/OnlineStoreTheme/209947361620`).
  Une première copie faite par erreur depuis l'ancien thème a été renommée
  « NE PAS PUBLIER - Rupture W512MW ancienne base » (`209945067860`).
- Nouveaux métachamps produit : « Disponibilité – titre » (`custom.dispo_titre`)
  et « Disponibilité – message » (`custom.dispo_texte`), renseignés sur 13
  produits : Sécurité Intégrale, Panorama, Panorama Duo (2 caméras), Vigilia
  Sécurité Renforcée, offre Élite double W512MW (2), PA573 Harmonie+, PA574
  Tranquillité+ (2), VIG506, VIG507, AM343, AM353, la caméra W512MW et sa
  version configurateur (W512MWC). Pour retirer le message : vider ces champs.
- Thème : snippet `dw-dispo-message` (encadré jaune placé par script juste
  au-dessus du premier bouton d'achat, rendu avant `</body>` sur les fiches) ;
  snippet `dw-dispo-panier` (ligne sous l'article dans `main-cart` et
  `cart-drawer`) ; pastille sur les cartes de l'accueil (`bf-home`) et de la
  page Black Friday (`bf-collection`) ; phrase ajoutée à la légende des paliers
  de l'encart Finale (accueil et page BF). Copies des snippets dans
  `theme/rupture-w512mw-2026/snippets/`.
- Fiche Notion de Franck : partie « 1 bis » ajoutée (packs concernés,
  expédition séparée, configurateur, packs non concernés). À resynchroniser
  dans Chatbase.
- Aperçu vérifié : message sur les fiches (mobile et ordinateur), absent des
  packs non concernés, pastilles (2 sur l'accueil, 4 sur la page BF), légende,
  panier et tiroir (ligne sous le pack et sous la caméra), aucune erreur Liquid.
- À faire au réapprovisionnement : vider les métachamps des 13 produits.
- 25/11 : « Rupture W512MW v2 25112026 (Claude) » publiée par le dirigeant
  (avertissement côté configurateur Lovable fait par lui). Contrôle en ligne :
  message visible au-dessus du bouton d'achat sur les 11 packs et la caméra
  (texte « 2 caméras » sur Panorama Duo, Élite double et PA574), absent des
  packs non concernés ; pastilles (2 accueil, 4 page BF) ; légende des paliers
  sur l'accueil et la page BF ; panier et tiroir : ligne sous le pack, la
  caméra et la caméra du configurateur ; accueil compact conservé (11 800 px) ;
  aucune erreur Liquid, pas de débordement mobile.

### Offre Ultime (27/11)

- Pack Ultime créé (Vision Duo + sirène intérieure WIS305), prix net
  399,90 / 449,90 / 499,90 / 549,90 € jusqu'au mardi 1er décembre 9h, sans
  bon d'achat. Détails : `theme/offre-ultime-2026/README.md`.
- Copie à publier : « Offre Ultime 27112026 (Claude) » (210124734804).
- Fiche Notion de Franck : partie 4 « L'Offre Ultime », anciens packs
  marqués « retirés de la sélection Black Friday ». À resynchroniser.
- 27/11 : « Offre Ultime 27112026 (Claude) » publiée par le dirigeant. Pack
  Ultime ajouté en tête de la collection Black Friday. Contrôle en ligne :
  encart Ultime visible sur la page BF (dès 399,90 € au lieu de 601,60 €,
  −33 %, « Fin dans 3 j 21 h »), carte Ultime en premier, anciens packs
  absents ; fiche Ultime (mobile et ordinateur) avec l'option panneau solaire
  au-dessus du bouton, 2 panneaux → 499,70 €, panier pack + 2 SPW503 ; aucun
  bon sur l'Ultime, bon et message W512MW toujours sur Sécurité Intégrale ;
  accueil : carrousel Ultime / Sécurité Intégrale / Vision Duo Solaire,
  mise en page compacte conservée ; aucune erreur Liquid.
- 27/11 : fichier de référencement Lalog des 4 Packs Ultime transmis et
  validé par le dirigeant.

### Rupture du contacteur WDS502Z et des packs Élite (30/11)

- Le contacteur de porte Zigbee WDS502Z est en rupture ; arrivée prévue entre
  le 10 et le 12 décembre. Tous les packs à base de centrale Élite en
  contiennent : ils passent en rupture eux aussi (stock « disponible » mis à 0
  à l'entrepôt 6 rue Léon Morane, bouton « Épuisé » sur la boutique).
- Stocks « disponible » avant la mise à 0 (pour mémoire, à remplacer par le
  stock réel à la réception) :

| Article | SKU | Disponible avant | Engagé (commandes en cours) |
| --- | --- | ---: | ---: |
| Contacteur de porte WDS502Z | DAWDS502Z | 869 | 0 |
| Configurateur WDS502Z | DAWDS502ZC | 666 | 26 |
| Lot de 3 WDS502Z (configurateur) | DAWDS502ZP3 | 157 | 0 |
| Starter pack Élite | PA501ZSTARTER | 473 | 0 |
| Configurateur Starter pack Élite | PA501ZSTARTERC | 395 | 8 |
| Offre exclusive Élite double W512MW | PA5012601-001 | 73 | 0 |
| Offre exclusive Pack Élite | PA5012601-003 | 70 | 0 |
| PA570 Zenguard | PA570 | 82 | 1 |
| PA571 Defense+ | PA571 | 98 | 0 |
| PA572 Horizon+ | PA572 | 99 | 0 |
| PA573 Harmonie+ | PA573 | 90 | 0 |
| PA574 Tranquillité+ | PA574 | 43 | 5 |

- Les commandes déjà passées (colonne « engagé ») ne sont pas touchées.
- Non concernés : centrale Élite seule (DAPA501Z) et sa version configurateur
  (DAPA501ZC), les autres accessoires Élite.
- Message de disponibilité (métachamps `custom.dispo_titre` / `custom.dispo_texte`)
  renseigné sur les 12 produits ci-dessus. WDS502Z et ses 2 versions
  configurateur : « Rupture de stock : retour prévu entre le 10 et le 12
  décembre ». Les 9 packs : « Pack momentanément épuisé : retour prévu entre le
  10 et le 12 décembre », avec un texte qui renvoie vers les packs Vigilia et
  Touch. Sur l'offre Élite double, PA573 et PA574, ce message remplace celui
  de la W512MW. Aucun changement de thème : l'encadré et la ligne du panier
  existent déjà (rupture W512MW du 25/11).
- Contrôle en ligne (thème « Offre Ultime 27112026 (Claude) ») : sur les 9
  fiches, message visible juste au-dessus du bouton « Rupture de stock »
  (grisé), sur mobile et sur ordinateur ; ajout au panier refusé (422) ;
  aucune erreur Liquid, pas de débordement mobile.
- Fiche Notion de Franck : partie « 1 ter » ajoutée, partie 1 bis et tableau
  de la Finale mis à jour. À resynchroniser dans Chatbase.
- À faire à la réception (10–12 décembre) : remettre le stock réel des 12
  articles, puis vider leurs deux métachamps « Disponibilité ».

### Packs Élite remis en vente, expédition entre le 15 et le 20 décembre (30/11)

- Décision du dirigeant : laisser les packs Élite et le WDS502Z en vente, avec
  « Expédition entre le 15 et le 20 décembre, livraison avant Noël » sur la
  fiche, dans une fenêtre à confirmer avant l'ajout au panier, et dans le
  panier. Réassort attendu : 600 WDS502Z (arrivée entre le 10 et le 12/12).
- Répartition des 600 contacteurs : 87 déjà dus aux commandes en attente
  (26 DAWDS502ZC, 8 Starters du configurateur ×2, 5 PA574 ×8, 1 PA570 ×5),
  456 ouverts à la vente, 57 de réserve. Contenu en WDS502Z : Starter 2,
  offres exclusives Élite 4, PA570 5, PA571 6, PA572 et PA573 7, PA574 8.

| Article | SKU | Stock ouvert | WDS502Z |
| --- | --- | ---: | ---: |
| Contacteur WDS502Z | DAWDS502Z | 30 | 30 |
| Configurateur WDS502Z | DAWDS502ZC | 130 | 130 |
| Lot de 3 WDS502Z | DAWDS502ZP3 | 5 | 15 |
| Starter pack Élite | PA501ZSTARTER | 15 | 30 |
| Configurateur Starter Élite | PA501ZSTARTERC | 40 | 80 |
| Offre Élite double W512MW | PA5012601-001 | 3 | 12 |
| Offre Pack Élite | PA5012601-003 | 5 | 20 |
| PA570 Zenguard | PA570 | 3 | 15 |
| PA571 Defense+ | PA571 | 3 | 18 |
| PA572 Horizon+ | PA572 | 3 | 21 |
| PA573 Harmonie+ | PA573 | 3 | 21 |
| PA574 Tranquillité+ | PA574 | 8 | 64 |
| Total | | | 456 |

- Métachamps : nouveau texte de `custom.dispo_titre` / `custom.dispo_texte`
  sur les 12 produits ; nouvelle définition « Disponibilité – confirmation
  avant ajout au panier » (`custom.dispo_popup`, booléen) activée sur les 12.
- Thème : copie « Précommande Élite 30112026 (Claude) »
  (`gid://shopify/OnlineStoreTheme/210350899540`), faite depuis le thème en
  ligne « Offre Ultime 27112026 (Claude) ». Nouveau snippet `dw-dispo-popup`
  rendu avant `</body>` sur les fiches (ligne ajoutée sous `dw-dispo-message`
  dans `layout/theme.liquid`). Copie : `theme/precommande-elite-2026/`.
- Aperçu vérifié (mobile et ordinateur) : fenêtre au clic sur le bouton
  principal et sur la barre collante ; « Annuler », Échap et clic sur le fond
  ne mettent rien au panier ; « J'ai compris » ajoute le pack (PA570, Starter,
  WDS502Z), et le pack + la carte SIM si elle est sélectionnée ; pas de
  fenêtre sur un pack non concerné (Essentiel) ; aucune erreur JavaScript.
- En ligne (sans attendre la publication) : packs commandables, message
  « Expédition entre le 15 et le 20 décembre, livraison avant Noël » au-dessus
  du bouton et dans le panier.
- Fiche Notion de Franck : partie 1 ter réécrite. À resynchroniser.
- À faire à la réception : remettre le stock réel, vider les métachamps
  « Disponibilité » et désactiver `custom.dispo_popup` des 12 produits.
- 30/11 vers 9h30 : « Précommande Élite 30112026 (Claude) » publiée par le
  dirigeant. Contrôle en ligne : fenêtre de confirmation et message sur PA570,
  PA574, offre Élite double, Starter et WDS502Z (« Annuler » : panier vide) ;
  Sécurité Intégrale garde son message W512MW sans fenêtre ; Essentiel sans
  message ni fenêtre ; accueil et page BF en place ; aucune erreur.

### Prolongation des offres Black Friday jusqu'au mardi 1er décembre 9h (30/11)

- Décision du dirigeant : toutes les offres Black Friday restent jusqu'au
  mardi 1er décembre 2026 à 9h (au lieu du lundi 30 novembre 23h59).
- Remises : les 11 remises « BF finale … (configurateur) » prolongées
  jusqu'au 2026-12-01T08:00:00Z (9h Paris). Montants, minimums et cumuls
  inchangés (contrôlés avant et après).
- Thème : copie « Prolongation BF 1er déc 9h 30112026 (Claude) »
  (`gid://shopify/OnlineStoreTheme/210354078036`), faite depuis le thème en
  ligne « Précommande Élite 30112026 (Claude) ». Toutes les dates de fin
  `2026-11-30T23:59:59+01:00` passées à `2026-12-01T09:00:00+01:00` (bandeau
  d'en-tête, accueil, page BF, encart Finale, bon d'achat des fiches et du
  panier, renvoi fiche, article, Starter Vigilia, llms.txt) et textes
  « 30 novembre » remplacés par « 1er décembre 9h ». À PUBLIER AVANT CE SOIR
  23h59 : sinon les blocs Black Friday disparaissent à minuit.
- Contrôle de la copie en aperçu : comptes à rebours à ~23 h, bandeau « Se
  termine demain à 9h00 », plus aucun « 30 novembre », fenêtre Élite
  conservée, aucune erreur Liquid ni JavaScript.
- Configurateur Lovable : dates et libellés passés à « mardi 1er décembre
  9h » (Finale, encart des 6 packs, devis), tests mis à jour (commit
  `007fc2b`), PAS ENCORE PUBLIÉ. Les devis déjà enregistrés gardent leur fin
  au 30/11 23h59 (non modifiés en base).
- Fiche Notion de Franck : échéances passées au mardi 1er décembre 9h.
- Mardi 1er décembre après 9h : fin de l'Offre Ultime (dépublier ou changer
  le prix, retirer de la collection et du carrousel) ; remettre les prix du
  DB502W (129,90), de la W503 (119,90) et du NutriVision (159,90) et vider
  leurs prix barrés ; les remises de la Finale et les blocs BF s'arrêtent
  seuls à 9h.

### Bandeau d'annonce en heure de Paris et formulaire de contact natif (30/11)

- Le dirigeant voyait « Se termine à 0h59 » sur le bandeau d'en-tête : l'heure
  de fin était calculée dans le fuseau de l'appareil du visiteur (appareil en
  avance d'une heure sur Paris). Dans la copie « Prolongation BF 1er déc 9h »,
  `sections/psi-bandeau.liquid` calcule désormais le jour et l'heure en heure
  de Paris (Intl.DateTimeFormat, Europe/Paris). Contrôle : « Se termine
  demain à 9h00 » avec des appareils réglés sur Paris, Athènes et New York.
- Formulaire de contact : la version publiée avait encore l'ancien formulaire
  (iframe Lovable). Le nouveau formulaire natif n'existait que dans la copie
  « Contact natif 28112026 (Claude) », jamais publiée. Ses 6 fichiers ont été
  ajoutés à la copie « Prolongation BF 1er déc 9h » (sommes MD5 identiques ;
  le gabarit ne diffère de l'actuel que par la nouvelle section et
  l'ancienne iframe désactivée). Les autres écarts de la copie « Contact
  natif » (accueil, fiche Pack Ultime) sont des versions plus anciennes : non
  repris. Contrôle en aperçu : page identique à la copie « Contact natif »
  (3 étapes, 9 champs, plus d'iframe), aucune erreur. Formulaire non envoyé
  pendant le test. Copie : `theme/contact-natif-2026/`.

### Fin du Black Friday et Offre de Noël (01/12)

- Constat : le thème en ligne le 01/12 était « Page Cloud responsabilité
  30112026 (Claude) » (autre session), issu de « Précommande Élite » : sans la
  prolongation (blocs Black Friday masqués depuis le 30/11 minuit), sans le
  formulaire de contact natif ni le bandeau en heure de Paris.
- Fait directement (en ligne tout de suite) :
  - prix habituels remis, prix barrés vidés : DB502W 129,90 €, W503 119,90 €,
    NutriVision 159,90 € ;
  - messages W512MW (10 produits) : « en raison d'une très forte demande »,
    plus de mention du Black Friday ni des remises ;
  - collection Black Friday renommée « Offres du moment », adresse
    `/collections/offres-du-moment` (redirection depuis l'ancienne), SEO mis à
    jour, DB502W, W503 et NutriVision retirés : restent les 6 packs et l'Offre
    de Noël ;
  - entrée « Black Friday » des menus « Menu PC 2 » et « Menu mobile »
    renommée « Offres du moment » ;
  - Pack Ultime renommé « Pack Alarme Offre de Noël | 2 caméras extérieures et
    sirène intérieure | Sans abonnement » (SEO aussi), SKU, variantes, prix et
    adresse `pack-alarme-ultime` inchangés ; 4 photos remplacées par la
    version « Offre de Noël ».
- Thème : copie « Noël et fin BF 01122026 (Claude) » (210450088276), détail
  dans `theme/noel-2026/README.md`. Contrôle en aperçu (mobile et
  ordinateur) : plus aucune mention du Black Friday sur 10 pages (accueil,
  Offres du moment, Offre de Noël, 3 packs, W503, Starter Vigilia, Élite,
  contact, panier), aucune erreur Liquid ni JavaScript, pas de débordement ;
  guirlande et neige visibles, formulaire de contact natif en place.
- Fiche Notion de Franck : renommée « Offres du moment — Offre de Noël et fin
  du Black Friday 2026 », Black Friday marqué terminé, Offre de Noël, prix
  habituels, bon d'achat dû pour les achats jusqu'au 01/12 9h. À
  resynchroniser dans Chatbase.
- Restent : envoi des bons le 15/12 ; réassort W512MW (5–10/12) et WDS502Z
  (10–12/12).
- 01/12, à la demande du dirigeant :
  - offre « 2e W503 à −50 % » remise : remise automatique « W503 – La 2ème à
    -50% » (2340706910548) réactivée, sans date de fin ; contrôle : 2 × W503 =
    179,85 € (119,90 + 59,95). Case « Afficher l'offre -50 % sur la 2e caméra »
    (`duo_offer`) cochée dans `templates/product.w503.json` de la copie « Noël
    et fin BF » ; bloc « Économisez avec le Pack Duo » vérifié en aperçu
    (179,85 € au lieu de 239,80 €). Fiche Franck mise à jour (partie 4 bis et
    résumé) ;
  - messages de disponibilité conservés tels quels jusqu'à réception : packs
    Élite et WDS502Z (expédition 15–20/12, fenêtre de confirmation), packs et
    caméra W512MW (5–10/12). Présents dans la copie « Noël et fin BF »
    (vérifié sur PA570, Sécurité Intégrale et la caméra W512MW).
- 01/12, « Noël et fin BF 01122026 (Claude) » publiée par le dirigeant.
  Contrôle en ligne : aucune mention du Black Friday, ancienne adresse
  `/collections/black-friday` redirigée vers « Offres du moment », section et
  bandeau de Noël (guirlande visible), fiche Offre de Noël (ajout au panier :
  « Pack Alarme Offre de Noël … — Vigilia (Wi-Fi) — 399,90 € »), Pack Duo sur
  W503 et W512MW, messages de disponibilité (Élite avec fenêtre, « Annuler »
  laisse le panier vide ; W512MW), formulaire de contact natif, aucune erreur.

### Offres équipements sur la page « Offres du moment » (01/12)

- Demande du dirigeant : ajouter « 2 caméras W512MW, la 2e à −50 % » et « 3
  prises à 49,90 € ». Remise automatique « W512MW – La 2ème à -50% » déjà
  active ; variante « Pack de 3 prises connectées SP502F » (DASP502FP3) à
  49,90 € (barré 89,70 €). Contrôle panier : 2 × W512MW = 239,85 €, pack de 3
  prises = 49,90 €.
- Collection : caméra W512MW et prise SP502F ajoutées en fin de liste
  (9 offres) ; description SEO mise à jour.
- Thème : copie « Offres équipements 01122026 (Claude) » (210453004628),
  depuis le thème en ligne. `sections/bf-collection.liquid` : nouveau réglage
  « Offres équipements » (une ligne par produit : handle | SKU | quantité |
  remise % sur la dernière unité | nom | sous-titre | badge) ; la carte affiche
  alors le prix du lot, le prix barré, le badge et lien vers la variante.
  `templates/collection.black-friday.json` : les 2 lignes, texte d'en-tête et
  mention des prix barrés.
- Aperçu vérifié (mobile et ordinateur) : « 2 caméras solaires rotatives
  W512MW — 239,85 € au lieu de 319,80 € — badge 2e à −50 % — Expédition entre
  le 5 et le 10 décembre » ; « 3 prises connectées SP502F — 49,90 € au lieu de
  89,70 € — badge 3 pour 49,90 € » ; aucune erreur. La fiche de la prise ne
  présélectionne pas la variante du lien, mais son bouton « Ajouter le pack »
  ajoute bien le lot de 3.
- Fiche Notion de Franck : 2 offres ajoutées (résumé et partie 4 bis).

### Vidéos Moast sur l'Offre de Noël (01/12)

- Vérification du thème en ligne « Offres équipements 01122026 (Claude) » :
  accueil, Offres du moment (9 cartes), Offre de Noël, Sécurité Intégrale,
  W503, W512MW, prise SP502F, PA570, contact, panier : conforme. Panier
  (draftOrderCalculate) : W512MW × 2 = 239,85 €, 3 prises = 49,90 €,
  W503 × 2 = 179,85 €, Offre de Noël Vigilia = 399,90 €. Point relevé : les
  remises automatiques W503 et W512MW ne se cumulent pas (combinesWith
  productDiscounts = false) : avec les 2 offres dans le même panier, seule la
  plus forte s'applique (réglage existant, non modifié).
- Le produit Offre de Noël n'a aucune vidéo associée dans Moast (pas de
  `moast.schema`) ; le bloc Moast était déjà dans son modèle, désactivé
  (`videos_packs` vide). Les associations se font dans l'application Moast.
- Vidéos existantes adaptées : vidéo produit de la caméra W503, Mode Maison,
  Carte SIM. Écartées : Pack Vision Duo (prix du Vision Duo), Installation
  « 2 prises » (l'Offre de Noël en demande davantage), caméra W512MW (absente
  du pack).
- Nouvelle vidéo « Offre de Noël » (`theme/noel-2026/video/`).
- Emplacement : copie « Vidéos Offre de Noël 01122026 (Claude) »
  (210458739028), réglage `videos_place` (voir README Noël). Test sur le Pack
  Sécurité Intégrale : vidéos à 836 px au lieu de 1 401 px sur ordinateur
  (sous la galerie), à 1 980 px au lieu de 2 171 px sur mobile ; puis retour à
  l'emplacement d'origine pour les autres packs.
- Vidéos associées par le dirigeant dans Moast (01/12, 10 h 13) : métachamp
  `moast.schema` du produit avec 4 vidéos, dans l'ordre Offre de Noël, caméra
  W503, Mode Maison, Carte SIM. Aperçu de la copie : titre « L'Offre de Noël en
  vidéo » sous la galerie sur ordinateur (820 px, visible au premier écran),
  après le bloc d'achat sur mobile ; la vidéo Offre de Noël se lit en plein
  écran ; aucune erreur. Le thème en ligne ne les affiche qu'après publication
  de la copie.
- Copie publiée par le dirigeant (01/12). Contrôle en ligne : vidéos de
  l'Offre de Noël sous la galerie (ordinateur) et après le bloc d'achat
  (mobile), lecture plein écran OK ; Sécurité Intégrale inchangée (vidéos sous
  la description) ; accueil, Offres du moment (9 cartes), fiches, messages de
  disponibilité, fenêtre Élite, contact et panier conformes, aucune erreur.
- Décisions du dirigeant (01/12) : les remises W503 et W512MW restent non
  cumulables ; les 6 autres packs gardent leurs vidéos sous la description
  (réglage `videos_place` = `bas`).

### Offre de Noël du configurateur sur l'accueil (04/12)

Demande : 5 % de remise en plus sur le configurateur jusqu'au 24 décembre
minuit, à mettre en avant sur l'accueil, et améliorer l'accueil (forte baisse
de la semaine).

Constat (lundi 30/11 au jeudi 3/12, comparé aux semaines précédentes) :
- Ventes de la semaine en baisse surtout à cause du configurateur : 1 commande
  par jour du 1er au 3/12 contre 2 à 3 avant le Black Friday. La boutique
  (canal Online Store) reste à son niveau habituel (8 à 14 commandes par jour).
- Visiteurs du configurateur venus du site : 250 à 340 par jour jusqu'au 30/11,
  puis 165, 160 et 124 du 1er au 3/12. Le configurateur lui-même ne se
  dégrade pas (rebond 22 à 27 %, durée stable) : c'est le passage du site vers
  le configurateur qui a chuté, depuis le retrait de l'encart Black Friday de
  l'accueil.
- Accueil sur ordinateur : rebond 73 % cette semaine (53 à 67 % avant), 83 %
  pour le trafic direct (74 % mi-novembre). Sur mobile : 58 % (51 % avant). Le
  premier écran ne montrait que l'Offre de Noël (Pack Ultime) ; le
  configurateur n'apparaissait qu'en 10e section.
- Offre du configurateur déjà prête côté Lovable (habillage Noël et −5 %,
  03/12) et 4 codes de palier actifs dans Shopify jusqu'au 25/12 0 h (heure de
  Paris), limités à la collection `accessoires-configurateurs`, minimum 300,
  450, 700 et 900 €. Test de calcul : kit Touch + caméra W503 (319,80 €),
  remise de 14,5 % appliquée. Aucune commande du configurateur n'a encore
  utilisé ces codes depuis le 03/12 : à vérifier que la version Noël est bien
  publiée dans Lovable (le domaine du configurateur n'est pas joignable depuis
  l'environnement de travail).

Copie « Configurateur Noël accueil 04122026 (Claude) » (210757714260), faite
à partir du thème en ligne « Audit S49 04122026 (Claude) » :
- `sections/bf-w503.liquid` (encart du configurateur, nom de fichier gardé) :
  réglage « Couleurs » Noël (bleu nuit et or, pastille rouge) ou Black Friday ;
  remise totale affichée au centième près (14,5 / 19,25 / 24 / 28,75 %, comme
  au paiement) ; nom dans l'éditeur « Encart configurateur ».
- `templates/index.json` : encart activé juste après l'Offre de Noël (2e
  section), du 03/12 11h30 au 24/12 23h59:59 (heure de Paris), compte à rebours,
  bouton « Composer mon alarme » vers `/pages/configurateur_2`. Disparaît seul
  après la date.
- `sections/header-group.json` : second message du bandeau d'annonce
  « Configurateur · Noël : 5 % de remise en plus sur votre alarme sur mesure »,
  en alternance avec l'Offre de Noël, fin le 24/12 23h59:59.
- `snippets/noel-offre.liquid` : sur mobile, le paragraphe de présentation de
  l'Offre de Noël est masqué (les puces disent la même chose) ; le bouton
  remonte de 760 à 609 px, au-dessus de la barre de boutons du bas d'écran.
- Contrôle de l'aperçu : encart à 1 211 px sur mobile (au lieu d'environ
  6 000 px pour la section configurateur) et à 960 px sur ordinateur (juste
  sous le premier écran) ; aucune erreur, pas de défilement horizontal.
- Copie publiée par le dirigeant (04/12, vers 16 h 50). Contrôle en ligne :
  encart configurateur en 2e section (paliers −14,5 / −19,25 / −24 / −28,75 %,
  compte à rebours, pastille blanc sur rouge), bandeau en alternance Offre de
  Noël / Configurateur sur toutes les pages, bouton de l'Offre de Noël visible
  au premier écran mobile ; Offres du moment (9 cartes), fiches (Offre de Noël
  avec ses vidéos, Sécurité Intégrale, W503, W512MW, prise SP502F, PA570),
  contact natif, page configurateur, packs et panier conformes ; aucune erreur,
  aucune erreur Liquid, pas de défilement horizontal.
- Aucune commande du configurateur avec les codes de Noël à cette heure : à
  surveiller dès la prochaine commande de plus de 300 €.
- Configurateur Lovable publié par le dirigeant (04/12, après la copie) : pas
  de nouvelle modification depuis le 03/12, c'est donc la version « Amélioré
  bandeau Noël » (habillage Noël, −5 %, codes de palier) qui est en ligne.
- Contrôle des 4 paliers dans Shopify (calcul de commande, articles du
  configurateur) : 319,80 € → −14,5 % ; 464,60 € → −19,25 % ; 729,50 € → −24 % ;
  904,30 € → −28,75 %. Sous le seuil d'un palier, son code ne s'applique pas et
  la remise habituelle du configurateur reste (464,60 € avec le code du palier
  700 € → −15 %). Pas de cumul entre la remise du configurateur et celle de
  Noël : c'est la remise totale qui s'applique, comme prévu.

### Fin de la rupture W512MW (07/12)

Réception des caméras W512MW annoncée pour le mardi 8 décembre : demande du
dirigeant de retirer partout les informations de rupture W512MW, en gardant
celles de la gamme Élite (WDS502Z, expédition entre le 15 et le 20 décembre).

- Boutique (effet immédiat, sans publication de thème) : métachamps
  `custom.dispo_titre` / `custom.dispo_texte` supprimés sur les 10 produits
  W512MW (caméra, caméra du configurateur, Sécurité Intégrale, Panorama,
  Panorama Duo, Vigilia Sécurité Renforcée, VIG506, VIG507, AM343, AM353).
  Textes d'origine sauvegardés dans
  `theme/rupture-w512mw-2026/metachamps-retires-07122026.md`. Les 12 produits
  Élite et leur fenêtre de confirmation sont inchangés.
- Thème : aucune modification nécessaire (encadré des fiches, ligne du panier
  et pastilles des cartes lisent ces métachamps). Seule mention écrite en dur :
  la légende par défaut des paliers dans `sections/bf-collection.liquid`, sur
  l'ancienne page Black Friday, qui redirige désormais (non visible).
- Configurateur Lovable (commit `ec61275`, 3 fichiers, à publier par le
  dirigeant) : retrait de la mention de rupture de la W512MW dans le catalogue,
  du badge et de la phrase de rupture dans le quiz, et des 3 messages de
  l'ancienne section des packs Black Friday. Messages Élite (contacteur de
  garage) conservés ; 12 tests réussis.
- Fiche Notion de Franck : partie 1 bis réécrite (W512MW de nouveau en stock,
  exception des packs Élite), mentions retirées de l'introduction et des
  parties 1 ter, 4 et 4 bis. À resynchroniser dans Chatbase.
- Contrôle en ligne : plus aucune mention de rupture W512MW sur Offres du
  moment, la caméra, les 7 packs concernés, la page des packs et l'accueil ;
  message Élite toujours présent sur PA570, Starter Élite et WDS502Z.
- À faire à la réception : remettre le stock réel de la W512MW dans Shopify
  (673 unités affichées depuis le 25/11).

### Fin du réassort WDS502Z et WDG501 (10/12)

Le dirigeant confirme que le contacteur WDS502Z et le contacteur de garage
WDG501 sont de nouveau en stock : retrait de toutes les mentions de rupture.

- Boutique (effet immédiat) : métachamps `custom.dispo_titre`,
  `custom.dispo_texte` et `custom.dispo_popup` supprimés sur les 12 produits
  (3 WDS502Z, Starter Élite et sa version configurateur, 2 offres exclusives
  Élite, PA570 à PA574). Textes sauvegardés dans
  `theme/precommande-elite-2026/metachamps-retires-10122026.md`. Aucun produit
  n'a plus de message de disponibilité.
- Thème : aucune modification (encadré, fenêtre et ligne du panier ne
  s'affichent que si les métachamps sont renseignés).
- Configurateur Lovable (commit `933852b`, à publier par le dirigeant) :
  mention de rupture du WDG501 retirée du catalogue et du quiz (badge
  « Livraison ~2 semaines »), test du devis adapté.
- Fiche Notion de Franck : partie 1 ter réécrite (WDS502Z, WDG501 et packs
  Élite de nouveau en stock), exception Élite retirée de la partie 1 bis,
  introduction et tableau de la Finale mis à jour. À resynchroniser.
- Contrôle en ligne : plus de message ni de fenêtre sur PA570, PA574, Starter
  Élite, offre exclusive Élite et WDS502Z ; bouton « Ajouter au panier »
  actif.
- Stocks à remettre au réel par le dirigeant : quantités ouvertes à la vente
  encore limitées depuis le 30/11 (au 10/12 : WDS502Z 24, configurateur
  WDS502Z 116, lot de 3 : 5, Starter 15, Starter configurateur 36, offres
  exclusives 3 et 5, PA570 1, PA571 3, PA572 3, PA573 2, PA574 97) ; WDG501
  vendu seul (DAWDG501) à 0, affiché « Épuisé » (version configurateur
  DAWDG501C : 176).
- Stocks vérifiés le 10/12 après la mise à jour du dirigeant (disponible,
  entrepôt 6 rue Léon Morane) : WDG501 149 (commandable de nouveau), WDG501
  configurateur 176, WDS502Z 600, WDS502Z configurateur 600, lot de 3 : 50,
  Starter Élite 30, offres exclusives Élite 30 et 30, PA570 à PA573 30 chacun.
  Inchangés depuis le matin : Starter Élite du configurateur 36 et PA574 97.
  Caméra W512MW 638 et version configurateur 413 : jamais recalés depuis la
  rupture du 25/11 (673 affichées alors). Tous les articles sont en vente.
- Chiffres confirmés par le dirigeant (10/12) : aucun ajustement de stock.
- Configurateur publié par le dirigeant (10/12) avec les retraits W512MW et
  WDG501 (non vérifiable d'ici : domaine du configurateur bloqué). Remise de
  Noël bien appliquée en ligne : 12 commandes du configurateur avec un code de
  palier Noël du 04/12 18h au 10/12 13h30 (aucune avant la publication du
  04/12), soit environ 2 par jour, tous paliers représentés.
- Fiche de Franck resynchronisée dans Chatbase par le dirigeant (10/12).

### Pack Sécurité Intégrale sur l'accueil (10/12)

- Demande : mettre en avant le Pack Sécurité Intégrale sous l'Offre de Noël et
  relancer les ventes maintenant que tout est en stock. Constat : depuis le
  01/12, Offre de Noël 12 packs, Essentiel 6, Sécurité Intégrale 3, Panorama 2,
  Panorama Duo 2, Vision Duo 1, Vision Duo Solaire 1.
- Copie « Sécurité Intégrale accueil 10122026 (Claude) » (211259097428) :
  nouvelle section « Pack mis en avant » en 3e position (argument : caméra
  solaire rotative qui ne se recharge jamais, choix de la centrale, économie en
  euros, encadré « Lequel choisir ? » vers l'Offre de Noël) et ligne « En stock
  · expédié aujourd'hui / demain » + « Livré avant Noël : commandez avant le
  vendredi 18 décembre à midi » sur ce pack et sur l'Offre de Noël. Détails :
  `theme/psi-accueil-2026/README.md`.
- Aperçu vérifié (mobile et ordinateur), aucune erreur. Date limite de Noël à
  confirmer par le dirigeant avant publication.
- Copie publiée par le dirigeant (10/12, vers 16 h 40), date limite « livré
  avant Noël » du vendredi 18 décembre à midi acceptée. Contrôle en ligne :
  accueil (Offre de Noël, encart configurateur, Pack Sécurité Intégrale à
  1 507 px sur ordinateur, hero) ; choix Touch : 469,90 € au lieu de 543,49 €,
  bouton vers la fiche avec la bonne variante ; lignes « En stock · expédié
  demain » et « Livré avant Noël » sur l'accueil (2) et Offres du moment (1) ;
  15 pages vérifiées sur mobile (Offres du moment 9 cartes, fiches avec vidéos,
  pack de 3 prises, PA570, WDS502Z, WDG501, packs, configurateur, contact
  natif, panier) : plus aucune mention de rupture, aucune erreur JavaScript ni
  Liquid, pas de défilement horizontal. Prix au calcul de commande : Touch
  469,90 €, Vigilia 369,90 €, aucune remise automatique ajoutée.

### Accueil de fin d'année, plus sobre (23/12, pour le 24/12)

- Demande : dernière semaine de ventes, Pack Sécurité Intégrale en avant, Pack
  Ultime gardé mais plus sobre, remerciement aux clients, un peu de Noël sans
  plus ; insister sur le stock, l'ouverture entre Noël et le Jour de l'An et
  les livraisons. Offre de 5 % du configurateur « sûrement » prolongée
  jusqu'au 31/12 à minuit.
- Copie « Fin d'année sobre 24122026 (Claude) » (212357579092), faite depuis
  le thème en ligne du 22/12 : remerciement (nouvelle section, fin seule le
  02/01) → Pack Sécurité Intégrale → Pack Ultime sobre (sans neige ni nœud,
  bleu et blanc, photo rognée pour masquer « Offre de Noël ») → encart
  configurateur « Fin d'année » jusqu'au 31/12 23h59 → accueil habituel.
  Bandeau : « En stock · Ouvert pendant les fêtes… » et « Fin d'année : 5 %
  en plus » jusqu'au 31/12. Détails : `theme/fin-annee-2026/README.md`.
- Aperçu vérifié (iPhone 13 et 1440 px) : ordre conforme, un seul H1, aucune
  erreur du thème.
- En attente : prolongation des 5 % à faire aussi dans Lovable (le
  configurateur s'arrête encore le 24/12 à 23h59) ; fiche Pack Ultime
  (description « Offre valable jusqu'au jeudi 24 décembre 2026 à minuit »).
- Prolongation des 5 % confirmée par le dirigeant (23/12) : Lovable modifié
  (commit 35ceddb : fin au 01/01/2027 0 h, textes « 31 décembre », tests à
  jour, 61 réussis), non publié. Les 4 codes de remise Noël du configurateur
  expirent encore le 25/12 à 0 h : prolongation à faire avec son accord.
- 24/12 : les 4 codes de remise Noël du configurateur sont prolongés jusqu'au
  31/12 23h59 (heure de Paris) avec l'accord du dirigeant ; taux et montants
  minimum inchangés, toujours actifs. À publier par le dirigeant : la copie
  de thème et le configurateur Lovable.
- 24/12 : haut de page refait en « Bleu nuit et or » (plus festif : guirlande
  lumineuse, étoiles, bouton « Voir nos packs en stock ») ; style clair gardé
  en option. Pack Ultime : encadré « Offre valable jusqu'au jeudi 31 décembre
  à 23 h 59. Ensuite, ce pack sera retiré ou son prix augmentera. » avec
  compte à rebours (accueil et Offres du moment), bloc de l'accueil masqué
  le 01/01 ; description de la fiche mise à jour en ligne dans le même sens.
- 24/12 (suite) : message du Pack Ultime simplifié à la demande du dirigeant,
  « L'offre se termine le jeudi 31 décembre. Profitez-en ! » (plus de mention
  de retrait ou de hausse de prix, plus de compte à rebours), sur l'accueil,
  Offres du moment et la fiche produit (en ligne). Flocons qui tombent ajoutés
  au remerciement et neige réactivée sur le bloc Pack Ultime.
- 24/12, après publication par le dirigeant : thème en ligne = « Fin d'année
  sobre 24122026 (Claude) ». Contrôle en ligne (1440 px et iPhone 13) : ordre
  remerciement → Sécurité Intégrale → Pack Ultime → configurateur → accueil
  habituel, un seul H1, flocons, étoiles et guirlande présents, bouton « Voir
  nos packs en stock », Pack Ultime 399,90 € au lieu de 601,60 € avec « L'offre
  se termine le jeudi 31 décembre. Profitez-en ! », encart configurateur
  « Jusqu'au 31 décembre · Fin dans 7 j 14 h », bandeau à deux messages, pas
  de défilement horizontal, aucune erreur JavaScript du thème ; Offres du
  moment : 9 cartes et même message. Les 4 codes du configurateur sont actifs
  jusqu'au 31/12 ; calcul de commande test (3 articles configurateur, 329,70 €)
  : 47,79 € de remise (14,5 %), conforme. Lovable : projet publié, version du
  23/12 (31 décembre) ; le sous-domaine du configurateur n'est pas joignable
  depuis l'environnement de contrôle. Fiche Pack Ultime : le modèle
  pack-gamme n'affiche pas la description, donc pas de mention du 31/12 sur la
  fiche.
- 24/12 : pastille « L'offre se termine le jeudi 31 décembre. Profitez-en ! »
  ajoutée sur la fiche Pack Ultime (réglages de fin d'offre dans pack-gamme),
  copie « Fiche Pack Ultime 31-12 24122026 (Claude) » (212392018260) à
  publier par le dirigeant. Détails : theme/fin-annee-2026/README.md.
- 24/12 (vers 10 h 30) : copie « Fiche Pack Ultime 31-12 24122026 (Claude) »
  publiée par le dirigeant et vérifiée en ligne (1440 px et iPhone 13) : pastille
  « L'offre se termine le jeudi 31 décembre. Profitez-en ! » visible sur la fiche
  Pack Ultime (399,90 € au lieu de 601,60 €), absente de la fiche Sécurité
  Intégrale ; accueil inchangé (remerciement bleu nuit avec flocons, Pack Ultime,
  encart configurateur, un seul H1) ; aucune erreur, pas de défilement horizontal.
