# Boîte DAEWOO EF503 — caméra extérieure PoE

Habillage Daewoo sur le gabarit du fabricant : boîte TS58 de **228 × 149 × 93 mm**, carton 300 g blanc renforcé W9, pelliculage mat, impression en quadrichromie. Version actuelle : **v2 (27/11/2026)**.

## Fichiers

| Fichier | Usage |
|---|---|
| **`EF503_DAEWOO_dossier_fournisseur.pdf`** | **Fichier à envoyer au fournisseur.** 3 pages en CMJN, textes vectorisés, annotations en anglais et en chinois. Page 1 : contrôle de calage sur le tracé de découpe. Page 2 : fichier d'impression avec fond perdu de 3 mm. Page 3 : rendus 3D de référence. |
| `EF503_impression_CMJN.pdf` | Page 2 seule : fichier d'impression en CMJN, textes vectorisés |
| `EF503_impression_RVB.pdf` | Même fichier d'impression en RVB, polices intégrées |
| `EF503_maquette_3D_avant.jpg` / `_arriere.jpg` | Rendus 3D de la boîte fermée |
| `EF503_a_plat_avec_gabarit.png` | Aperçu à plat avec le tracé de découpe |
| `EF503_face_principale.png` | Face principale seule, pour la fiche produit ou les réseaux sociaux |

## Répartition des faces

- **Couvercle (face principale)** : logo, EF503, visuel produit, arguments PoE (avec adaptateur secteur inclus), 1080p et Métal, « Sans abonnement », pictos.
- **Face avant** : explication du PoE (un seul câble pour l'image et l'alimentation), alternative avec l'adaptateur secteur fourni (câble de 3 m), schéma de raccordement.
- **Côté droit** : application Daewoo Home Connect (QR code, badges des stores) et engagements de la marque.
- **Dos** : caractéristiques en 4 langues, mentions légales, importateur, EAN 3760285866513, logos réglementaires, encart blanc pour l'étiquette usine.
- **Côté gauche** : fiche technique FR/EN.
- **Rabat intérieur** (imprimé tête-bêche, visible à l'ouverture) : message de bienvenue et 3 étapes d'installation.

## Modifications v2

- Adaptateur secteur inclus, avec un câble d'alimentation de 3 m : mentionné sur le couvercle, la face avant, le dos (4 langues), la fiche technique et le rabat intérieur.
- Carte microSD : jusqu'à 128 Go (au lieu de 256 Go).
- Vision nocturne : « infrarouge ou couleur », sans distance.
- Fiche technique : « Zones » retiré de la ligne Détection. Le poids est regroupé avec les dimensions pour libérer une ligne au câble d'alimentation.

## Points restant à vérifier

1. **QR code** : c'est le même lien que sur l'IP506P (`a.smart321.com/kodaksmartlife`). Vérifier qu'il ouvre bien Daewoo Home Connect.
2. **Adresse de l'importateur** : 15 Allée James Watt, Immeuble 2000 Watt, 33700 Mérignac. L'adresse de la boutique dans l'admin Shopify est encore l'ancienne.
3. **Sens du couvercle** : il se lit depuis la face avant. À vérifier sur une maquette blanche à cause de la languette de suspension.
4. **Logo Triman et Info-tri** : obligatoires en France, ils ne figuraient pas sur l'IP506P. À vérifier avec votre éco-organisme.

## Étiquette produit (à coller sur la caméra)

Dossier `etiquette/`, version 3 du 04/12/2026. Elle remplace l'étiquette générique du fournisseur (modèle BG622).

- **Format** : 60 × 35 mm, coins arrondis de 1,5 mm. Ce sont les proportions de l'étiquette du fournisseur, à lui faire confirmer.
- **Impression** :
  - papier blanc non imprimé ;
  - textes en noir seul (K) pour qu'ils restent nets en petite taille ;
  - logo DAEWOO en rouge (C0 M88 Y88 K9).
- **Matière demandée** : étiquette PET ou PP blanche, étanche, avec un adhésif qui résiste à l'extérieur.
- **Contenu** :
  - logo et modèle ;
  - désignation en français et en anglais ;
  - alimentation DC 12 V 1 A · PoE ;
  - lot de fabrication 2701DS ;
  - numéro de série : plage laissée en blanc, que l'usine imprime sur chaque caméra (consigne sur le BAT) ;
  - QR code de l'application ;
  - importateur (Liz Invest SAS, adresse et e-mail) ;
  - avertissement sur la garantie en français et en anglais ;
  - marquage CE (5 mm) et poubelle barrée avec sa barre ;
  - « Fabriqué en Chine · Made in China ».
- **Logo « 10 » retiré** : c'est le logo RoHS chinois, sans objet en Europe. Le marquage CE, absent de l'étiquette du fournisseur, est ajouté.

| Fichier | Contenu |
|---|---|
| `etiquette/EF503_etiquette_dossier_fournisseur.pdf` | À envoyer au fournisseur. Page 1 : BAT avec l'étiquette agrandie et cotée, et les consignes en anglais et en chinois. Page 2 : fichier d'impression à taille réelle |
| `etiquette/EF503_etiquette_impression_CMJN.pdf` | Fichier d'impression seul, textes vectorisés |
| `etiquette/EF503_etiquette_apercu.png` | Aperçu |

Pour régénérer l'étiquette (données dans la clé `etiquette` de `produit.json`, valeurs par défaut dans `marque.json`) :

```bash
python3 packaging/_moteur/etiquette.py packaging/EF503
```

Historique de l'étiquette :
- **v3 (04/12/2026)** : ajout de la ligne « N° de série · Serial number ». La valeur est imprimée par l'usine sur chaque caméra.
- **v2 (04/12/2026)** : la date de fabrication est remplacée par le lot de fabrication 2701DS. L'alimentation précise 12 V 1 A.
- **v1 (04/12/2026)** : première version.

## Guide d'installation rapide

Dossier `guide/`, version 5 du 07/12/2026, **prête à imprimer**. Livret A5 de 24 pages : 12 pages en français, puis les 12 mêmes pages en anglais. La structure et le style (bleu marine) reprennent le guide de la W512MW.

Pages :
1. couverture ;
2. garantie limitée à deux ans ;
3. précautions d'utilisation (adaptées à une caméra extérieure PoE) et entretien ;
4. recyclage et déclaration de conformité UE ;
5. contenu de l'emballage et caractéristiques ;
6. alimentation et raccordement : PoE ou adaptateur secteur, avec un schéma pour chaque cas ;
7. présentation de la caméra (photo du fournisseur, légendes traduites), carte microSD et bouton reset ;
8. installation de l'application, puis étape 1 de la connexion (mode appairage) ;
9. étapes 2 et 3 : ajout par Bluetooth avec la capture de l'application (détection automatique, aussi pour une caméra raccordée en RJ45 ou PoE), ajout par QR code en secours, nom de la caméra ;
10. interface de l'application et paramètres ;
11. montage (2 à 3 m de hauteur, perçage, 4 étapes) ;
12. dos de couverture.

Déclaration de conformité UE (page 4) :
- **Source** : certificat CE-RED n° AT18220WC300101 du laboratoire Anbotek (07/04/2023), copié dans `conformite/`. Il couvre la famille Vstarcam CS58Q, dont le modèle **CS58Q-POE**, qui est la base de l'EF503. Les rapports de test complets (archive de 58 Mo envoyée le 04/12/2026) ne sont pas versionnés.
- **RoHS** : certificat Anbotek AT18300RC300272 (10/04/2023, rapport 18300RC30027201), même famille CS58Q dont CS58Q-POE, copié dans `conformite/`.
- **Directives** : 2014/53/UE (RED) et RoHS 2011/65/UE modifiée par (UE) 2015/863. La sécurité et la compatibilité électromagnétique d'un équipement radio relèvent des articles 3.1 a et 3.1 b de la RED : les directives 2014/35/UE et 2014/30/UE ne sont donc plus citées à part.
- **Normes** : celles du certificat, classées par article. Les normes Wi-Fi 5 GHz (EN 301 893, EN 300 440) ne sont pas citées, car l'EF503 est vendue en Wi-Fi 2,4 GHz seulement.
- **Radio** : 2 400 – 2 483,5 MHz. Wi-Fi : 18,53 dBm PIRE au maximum (annexe du certificat). Bluetooth 5.2 : 10 dBm au maximum, d'après la fiche du module radio envoyée par le fournisseur le 07/12/2026 (`conformite/Fiche_module_Bluetooth_EF503.png`, valeur typique 5 dBm). C'est la puissance de sortie du module, pas une PIRE mesurée par un laboratoire.
- **Signature** : David Haddad, pour LIZ INVEST SAS, datée du 4 décembre 2026.

Points à faire valider par le fournisseur :
- le nom EF503 ne figure pas sur le certificat. Demander l'ajout d'EF503 à la liste des modèles, ou une attestation d'équivalence EF503 = CS58Q-POE, à garder dans le dossier technique ;
- le certificat couvre aussi le Wi-Fi 5 GHz. Si l'EF503 peut s'en servir, il faut ajouter ses bandes et ses puissances au guide ;
- **Bluetooth** : la puissance est connue (fiche du module, 07/12/2026), mais aucun des rapports CE ne teste le Bluetooth (seul le Wi-Fi 2,4 et 5 GHz l'est). Le rapport d'essai Bluetooth (ETSI EN 300 328) reste à obtenir : la fiche du module ne remplace pas un essai. Tant que sa référence manque, la déclaration A4 porte la mention PROJET et ne doit pas être signée ni publiée ;
- **cybersécurité** (règlement délégué (UE) 2022/30, RED art. 3.3 d et e, obligatoire depuis le 1er août 2025) : aucun rapport EN 18031-1 / EN 18031-2. Demandé le 08/12/2026, voir plus bas ;
- emplacement du lecteur microSD : confirmé par la photo du fournisseur du 08/12/2026 (`guide/images/fournisseur_trappe_microSD.png`). La trappe est sous la caméra, fixée par 4 vis, et le haut-parleur est fixé dessus.

Déclaration dans le guide : c'est un résumé. Il renvoie donc à la déclaration complète, publiée sur daewoo-security.fr/pages/declarations-conformite (directive RED art. 10.9), ajout du 07/12/2026. Le PDF de la déclaration EF503 y sera ajouté une fois ses informations complétées.

Fichier pour l'usine : `guide/EF503_guide_dossier_fournisseur.pdf` (fiche d'impression anglais / chinois, puis le fichier d'impression), un seul livret de 24 pages comme l'IF505. Message d'envoi et demandes restantes : `message_fournisseur.md`.

Corrections par rapport au guide de la W512MW : numéros de directives (2012/30/EU et 2015/65/EU dans la W512MW), produits cités (IP501 et EP501), bande et puissance d'émission ajoutées.

| Fichier | Contenu |
|---|---|
| `guide/EF503_guide_installation_FR_EN.pdf` | PDF numérique (lecture à l'écran, site, relecture) |
| `guide/EF503_guide_dossier_fournisseur.pdf` | **À envoyer à l'usine** : fiche d'impression anglais / chinois, puis le fichier d'impression |
| `guide/EF503_guide_impression_CMJN.pdf` | PDF d'impression : CMJN, textes vectorisés, fond perdu de 3 mm (154 × 216 mm). Il n'est généré que lorsque toutes les informations à confirmer sont renseignées |
| `guide/EF503_guide_apercu.png` | Planche de toutes les pages |
| `guide/contenu.json` | Texte de toutes les pages |
| `guide/images/EF503_presentation.jpg` | Photo du fournisseur utilisée en page 7 (légendes anglaises masquées et remplacées) |
| `guide/images/app_fr_ajout_bluetooth.jpg` / `app_en_ajout_bluetooth.jpg` | Capture « Ajouter un appareil » de la page 9 : « AI Smart Camera » remplacé par « Caméra EF503 », textes traduits dans la version anglaise. Capture d'origine : `capture_ajout_bluetooth_source.jpg` |

Plus aucune information à confirmer dans le guide : la puissance Bluetooth (10 dBm) a été reçue le 07/12/2026.

Confirmé le 04/12/2026 : kit de fixation fourni, appui de 8 secondes sur le bouton reset, ajout automatique par Bluetooth après un reset.
Confirmé le 06/12/2026 : une caméra raccordée en RJ45 ou en PoE s'ajoute aussi par Bluetooth (détection automatique, installation en quelques secondes).

Pour régénérer le guide :

```bash
python3 packaging/_moteur/guide.py packaging/EF503 --brouillon   # PDF numérique et aperçu
python3 packaging/_moteur/guide.py packaging/EF503               # + PDF d'impression si tout est confirmé
```

**Captures de l'application floues à l'impression (retour du fournisseur, 22/12/2026)** :
- **Cause principale** : les captures de l'application (`packaging/_moteur/assets/guide/app_fr/` et `app_en/`) viennent du guide de la W512MW et ne font que 180 à 216 px de large. Le texte de l'application n'y fait que 3 à 5 px de haut : il ne peut pas être net une fois imprimé, quel que soit le réglage.
- **Cause secondaire, corrigée le 22/12/2026** : le fichier d'impression recompressait ces images en JPEG à chaque passage dans Ghostscript (deux fois pour le dossier fournisseur), ce qui ajoutait des taches autour du texte. Les images sont désormais gardées sans perte : fichiers plus nets, mais plus lourds (dossier fournisseur de 12 Mo au lieu de 8 Mo).
- **À faire** : remplacer les 13 captures, en français et en anglais, par des captures d'origine prises sur le téléphone (au moins 1080 px de large, sans compression), puis régénérer les guides EF503 et IF505 (qui utilise 6 de ces captures). La capture Bluetooth (`guide/images/app_*_ajout_bluetooth.jpg`, 924 × 2000 px) est assez fine.

Historique du guide :
- **Fichiers d'impression du 22/12/2026** : images sans recompression JPEG. Contenu inchangé (version 5).
- **v4 (06/12/2026)** : page 9 refaite. La méthode Bluetooth est présentée en premier avec la capture de l'application, et vaut aussi pour une caméra raccordée en RJ45 ou PoE ; la méthode QR code passe en secours.
- **v3 (04/12/2026)** : méthode d'ajout par Bluetooth (pages 8 et 9, caractéristiques), RoHS et Bluetooth dans la déclaration, kit de fixation et reset de 8 secondes confirmés.
- **v2 (04/12/2026)** : déclaration UE complétée d'après le certificat CE (normes, puissance, date), page 7 refaite avec la photo du fournisseur (lecteur microSD intégré, bouton reset sur le câble).
- **v1 (04/12/2026)** : première version.

## Déclaration UE de conformité

Dossier `conformite/`. Le fournisseur n'en fournit pas : les certificats Anbotek attestent des essais, mais la déclaration doit être établie et signée par LIZ INVEST SAS, qui met le produit sur le marché sous la marque DAEWOO. Elle suit l'annexe VI de la directive 2014/53/UE : produit, responsable de la mise sur le marché, normes appliquées, essais, accessoires, bandes de fréquences et puissances, signature.

| Fichier | Contenu |
|---|---|
| `conformite/EF503_declaration_UE_conformite.pdf` | Déclaration en français (page 1) et en anglais (page 2), A4 |
| `conformite/EF503_declaration_UE_apercu.png` | Aperçu |
| `conformite/declaration.json` | Texte de la déclaration |
| `conformite/Certificat_CE-RED_AT18220WC300101_CS58Q.pdf` | Certificat CE-RED du laboratoire (Wi-Fi) |
| `conformite/Certificat_RoHS_AT18300RC300272_CS58Q.pdf` | Certificat RoHS du laboratoire |
| `conformite/Attestation_EN18031_BCTC2510328054C_CB54-Y.pdf` | Attestation cybersécurité BCTC (EN 18031-1 et -2) du 11/11/2025. Elle ne cite pas encore l'EF503 : extension demandée |

Tant qu'il reste des informations à confirmer (Bluetooth, cybersécurité), la déclaration porte la mention « PROJET » et ne doit pas être signée ni diffusée. Elle se conserve 10 ans avec le dossier technique, et se fournit sur demande aux autorités et aux places de marché.

```bash
python3 packaging/_moteur/declaration.py packaging/EF503
```

## Réponses du fournisseur du 07/12/2026

- **Bluetooth** : le fournisseur n'a aucun rapport d'essai Bluetooth (« utilisé seulement pour l'appairage »). Ce n'est pas une exemption : tout émetteur radio doit respecter ETSI EN 300 328 et le rapport doit figurer dans le dossier technique. Demandé : le rapport CE du module Wi-Fi / Bluetooth (fabricant du module), ou un essai Bluetooth sur l'EF503 (Anbotek). La déclaration A4 reste en PROJET.
- **Déclaration du fournisseur** (`conformite/DoC_fournisseur_projet_2025-02-11.docx`, projet non signé) : elle cite l'EF503 avec la CS58Q-POE, ce qui sert de preuve d'équivalence. À corriger avant signature : RoHS absente ; normes différentes des rapports (EN IEC 62368-1:2020 et EN 50665:2017 citées, alors que le rapport Anbotek est en EN 62368-1:2014+A11:2017) ; phrase d'équivalence EF503 = CS58Q-POE à ajouter ; Bluetooth absent de la description radio ; phrase tronquée ; date de février 2025. Elle ne cite que le Wi-Fi 2,4 GHz (pas d'EN 301 893) : l'EF503 n'utiliserait donc pas le 5 GHz, à faire confirmer.
- **Adaptateur 12 V 1 A** (JinHeChuan JHC-A394, modèle probable JHC-A394120100E) :
  - sécurité : certificat GTS GTSC20250325008-1-01 du 03/06/2025, EN IEC 62368-1:2020+A11:2020 (`conformite/Adaptateur_JHC-A394_CE-LVD_GTSC20250325008-1-01.pdf`). Rapport complet de 87 pages non versionné, à garder dans le dossier technique ;
  - CEM : aucun certificat ni rapport (EN 55032, EN 55035, EN 61000-3-2 et -3-3). À demander ;
  - **efficacité énergétique : non conforme en l'état**. La fiche (`conformite/Adaptateur_JHC-A394_specification_12V1A.doc`) annonce le niveau V d'Energy Star : rendement moyen de 77,76 % et 0,3 W à vide. Le règlement (UE) 2019/1782 impose pour 12 W au moins 83,3 % de rendement moyen, 73,3 % à 10 % de charge et 0,10 W au plus à vide (niveau VI). Un adaptateur de niveau V ne peut pas être vendu dans l'UE : demander un adaptateur de niveau VI avec son rapport d'essai.
- **Photos du produit** : annoncées par le fournisseur.

## Réponses du fournisseur du 08/12/2026

Réponse proposée : `message_fournisseur.md`, dernière section.

1. **Nouveau rapport EN 300 328 au nom de l'EF503** : le fournisseur le propose. Accepté, à condition que le Bluetooth soit testé (EN 300 328 V2.2.2), que les essais CEM (EN 301 489-1 et -17) et d'exposition (EN IEC 62311) couvrent aussi le Bluetooth, et que l'essai se fasse sur un échantillon de série par un laboratoire accrédité. Mise à jour de la sécurité vers EN IEC 62368-1:2020 demandée si possible. Coût et délai demandés avant lancement.
2. **Certificat RoHS inchangé** : accepté si l'EF503 est identique à la CS58Q-POE testée en avril 2023 (même carte, mêmes composants, mêmes matériaux), confirmé par écrit (phrase d'équivalence dans la déclaration signée du fournisseur).
3. **Adaptateur** : le fournisseur dit joindre un rapport d'essai mis à jour. **Il n'a pas été reçu ici** : à transmettre pour vérification avant d'envoyer la réponse. Le document d'efficacité énergétique (règlement (UE) 2019/1782) est attendu sous quelques jours. Rappel : la fiche cite le niveau V (77,76 % et 0,3 W, qui sont les seuils du niveau V). Seules des valeurs mesurées d'au moins 83,3 % de rendement moyen, 73,3 % à 10 % de charge et 0,10 W au plus à vide rendent l'adaptateur conforme. Sinon, il faut un adaptateur de niveau VI. RoHS de l'adaptateur également demandé.
4. **Lecteur microSD** : photo reçue (`guide/images/fournisseur_trappe_microSD.png`). Elle confirme le guide : trappe sous la caméra, 4 vis, joint d'étanchéité, haut-parleur fixé sur la trappe et relié par deux fils. Précision possible au guide (v6) : « sous la caméra, trappe fixée par 4 vis ; le haut-parleur est fixé sur la trappe, ne tirez pas sur ses fils ».
5. **Cybersécurité (non soulevé par le fournisseur)** : depuis le 1er août 2025, le règlement délégué (UE) 2022/30 rend obligatoires les exigences de l'article 3.3 d (protection du réseau) et e (données personnelles et vie privée) de la RED pour les équipements radio connectés à internet. Les normes harmonisées sont EN 18031-1:2024 et EN 18031-2:2024. Elles sont citées au JOUE avec des restrictions : si l'une s'applique (par exemple un mot de passe que l'utilisateur peut choisir de ne pas définir), un organisme notifié doit intervenir. L'EF503 annonce le protocole RTSP : demander comment l'accès local est protégé (mot de passe par défaut). Les références sont déjà dans la déclaration, avec un champ à compléter. Sans ce rapport, l'EF503 ne peut pas être mise sur le marché.

## Réponses du fournisseur du 09/12/2026

Réponse proposée : `message_fournisseur.md`, dernière section.

1. **Essais en laboratoire** (Bluetooth, CEM, exposition) : lancés selon nos demandes, environ 3 semaines, **700 USD**. Réponse : demander d'abord si un rapport radio récent (CS58-Y ou même module) inclut déjà le Bluetooth. Sinon, demander au fournisseur de prendre le coût en charge, puisque sa déclaration annonçait l'EN 300 328 sans essai Bluetooth.
2. **RoHS de 2023** : le fournisseur vérifie s'il y a eu des changements de composants ou de conception. Sans changement, le certificat AT18300RC300272 reste valable : confirmation écrite attendue.
3. **Adaptateur JHC-A394** : rapports reçus, non versionnés (13 et 15 pages, à garder dans le dossier technique) :
   - RoHS : rapport Ding Hua DH2025020033 du 28/03/2025, laboratoire accrédité CNAS L16762. Il couvre le JHC-A394 et les 10 substances. Résultat : conforme ;
   - REACH : rapport DH2025020033-1 du 28/03/2025, SVHC ≤ 0,1 %. Résultat : conforme.

   Restent à recevoir : le rapport d'efficacité énergétique (règlement (UE) 2019/1782) et le rapport CEM. Le CEM est peut-être le « rapport mis à jour » annoncé le 08/12, qui n'a pas été transmis ici.
4. **Lecteur microSD** : noté.
5. **Cybersécurité EN 18031** : le fournisseur a une attestation BCTC (Shenzhen BCTC Testing) n° BCTC2510328054C du 11/11/2025, demandée par Shenzhen Vstarcam (`conformite/Attestation_EN18031_BCTC2510328054C_CB54-Y.pdf`, un seul document pour les deux normes, reçu en double). Rapports cités : BCTC2510328054-1E (EN 18031-1, art. 3.3 d) et BCTC2510328054-2E (EN 18031-2, art. 3.3 e). Modèle testé : CB54-Y, avec 65 modèles en annexe. **Ni l'EF503, ni la CS58Q-POE, ni la CS58-Y n'y figurent.** Le fournisseur va faire ajouter la « CS58-Y ».
   - **Incohérence de modèle à lever** : les certificats CE et RoHS (Anbotek) portent sur la CS58Q-POE, et le fournisseur parle maintenant de la CS58-Y. Il faut savoir quel modèle est l'EF503, et faire figurer l'EF503 et ce modèle dans tous les rapports.
   - L'ajout d'un modèle n'est valable que si le logiciel, les fonctions de sécurité, l'application et le cloud sont les mêmes que ceux du modèle testé. À faire écrire par le laboratoire.
   - À recevoir : les deux rapports complets (pas seulement l'attestation), et la confirmation écrite qu'aucune restriction de publication des normes au JOUE ne s'applique, sinon il faut un organisme notifié.
6. **Adaptateur** : modèle exact confirmé, **JHC-A394120100E**. Captures de l'accès RTSP local annoncées.

## Régénérer les fichiers

La boîte est décrite par `produit.json`, `gabarit.json` et `images/EF503.png`. Elle se reconstruit avec le moteur commun `packaging/_moteur/` (c'est aussi l'exemple de référence de l'agent `/boite-produit`) :

```bash
python3 packaging/_moteur/construire.py packaging/EF503 --brouillon   # contrôle rapide
python3 packaging/_moteur/construire.py packaging/EF503               # tous les livrables
```

Le build complet réécrit les fichiers de ce dossier. Les fichiers v2 livrés le 27/11/2026 ont été produits par le premier script, propre à l'EF503 (historique git, commit a83b7e5). Le moteur reproduit le même design ; seuls quelques blocs (badges des stores, note PoE) sont décalés de 1 à 3 mm.
