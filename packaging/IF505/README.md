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
  - le guide FR/EN (livret 74 × 85 mm).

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
4. **Cybersécurité (bloquant pour la mise en vente).** Depuis le 1er août 2025, le règlement délégué (UE) 2022/30 rend obligatoires les exigences de l'article 3.3 d et e de la RED (protection du réseau, données personnelles et vie privée) pour les équipements radio connectés à internet. Les normes harmonisées sont EN 18031-1:2024 et EN 18031-2:2024. Le certificat NTEK ne couvre que les articles 3.1 a, 3.1 b et 3.2, et la déclaration DoC-IF505-01 ne cite pas ce règlement. Demande au fournisseur du 08/12/2026 dans `message_fournisseur.md` : le rapport N26081405707E, absent des fichiers reçus, est peut-être ce rapport. À réception : déclaration DoC-IF505-02 avec le règlement et les normes, puis remplacement du PDF dans les Fichiers Shopify (même nom). D'ici là, ne pas publier la page des déclarations ni mettre l'IF505 en vente.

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

Dossier `guide/`, **version 3 du 11/12/2026, prête à imprimer**. Livret de **74 × 85 mm** (format du manuel TC690 du fournisseur, à sa demande), **32 pages** agrafées : 16 pages en français, puis 16 pages en anglais (couverture anglaise page 17). Texte courant d'environ 6,5 pt. Il remplace le guide A5 v2 et le manuel TC690 du fournisseur.

C'est une version condensée du guide A5 : un **QR code « Guide complet en ligne »** (page 2 et page 18) renvoie au guide A5 complet (voir plus bas).

Pages en français (l'anglais suit le même ordre, la connexion tient sur 2 pages au lieu de 3, et la page 32 est le dos de couverture) :
1. couverture ;
2. contenu de l'emballage et QR code du guide complet ;
3. présentation de la caméra (dessin du fournisseur, légendes traduites) et voyant lumineux ;
4. carte microSD et bouton reset (5 secondes) ;
5. caractéristiques ;
6. installation de l'application (3 captures) ;
7 à 9. connexion de la caméra en 3 étapes, par Bluetooth (capture « Ajouter un appareil »), et caméra non détectée ;
10 et 11. pose sur une vitre en 4 étapes illustrées, double vitrage ;
12. pose sur une table ou une surface métallique, support d'angle en option (sa notice est dans `packaging/SUPIF505/`) ;
13. en cas de problème (5 cas) ;
14. précautions (−10 °C à +55 °C, vie privée) et entretien ;
15. déclaration UE de conformité simplifiée (texte de l'annexe VII de la RED, adresse de la déclaration complète, bandes de fréquences et puissances, restriction 5 GHz à l'intérieur) et recyclage ;
16. garantie de deux ans.

| Fichier | Contenu |
|---|---|
| `guide/IF505_guide_dossier_fournisseur.pdf` | **À envoyer à l'usine** : fiche d'impression anglais / chinois (74 × 85 mm, 32 pages, piqûre à cheval 2 agrafes, papier du TC690, ordre des pages), puis le fichier d'impression |
| `guide/IF505_guide_impression_CMJN.pdf` | PDF d'impression : CMJN, textes vectorisés, texte noir en noir seul, fond perdu de 3 mm (80 × 91 mm) |
| `guide/IF505_guide_installation_FR_EN.pdf` | PDF numérique (relecture) |
| `guide/IF505_guide_apercu.png` | Planche de toutes les pages |
| `guide/contenu.json` | Texte de toutes les pages |
| `guide/images/` | Dessins extraits de la notice du fournisseur, et captures « Ajouter un appareil » avec la vignette et le nom de l'IF505 |

Confirmé par le fournisseur le 07/12/2026 : reset de 5 secondes (réglages d'usine, mode « network provisioning »), ajout par Bluetooth seulement (pas de QR code), carte microSD de 128 Go testée.

Wi-Fi 5 GHz : il n'est pas annoncé aux clients (boîte, caractéristiques et étapes du guide ne parlent que du 2,4 GHz, décision du 06/12/2026). En revanche, le rapport N26081405704E montre que la C690 émet en 5 GHz (5 150 – 5 250 MHz) : la bande et sa puissance figurent donc dans la déclaration du guide et dans la déclaration complète, qui doivent couvrir toutes les fonctions radio du produit.

### Guide complet en ligne

Dossier `guide_complet/` : l'ancien guide A5 de 24 pages (version 2 du 07/12/2026), conservé tel quel. Il n'est plus imprimé.

- Fichier Shopify `DAEWOO_IF505_guide_complet_FR_EN.pdf` (déposé le 11/12/2026) : https://cdn.shopify.com/s/files/1/0326/3132/4811/files/DAEWOO_IF505_guide_complet_FR_EN.pdf
- Adresse courte du QR code : **daewoo-security.fr/guide-if505**, redirection Shopify (Boutique en ligne > Navigation > Redirections d'URL) vers ce fichier.
- Si le guide complet change : remplacer le fichier Shopify. Si Shopify lui donne un autre nom, modifier la redirection : le QR code imprimé ne change pas.

Pour régénérer les guides :

```bash
python3 packaging/_moteur/guide.py packaging/IF505 --brouillon                          # livret : PDF numérique et aperçu
python3 packaging/_moteur/guide.py packaging/IF505                                      # livret : + PDF d'impression et dossier fournisseur
python3 packaging/_moteur/guide.py packaging/IF505 --source guide_complet --brouillon    # guide complet A5
```

## Déclaration UE de conformité

Dossier `conformite/`, référence DoC-IF505-01 du 7 décembre 2026, signée par David Haddad pour LIZ INVEST SAS. Document A4 en français et en anglais (annexe VI de la directive RED), à garder 10 ans dans le dossier technique et à fournir sur demande.

- **Certificat CE-RED** : NTEK n° N26081405702E du 28/09/2026. Il couvre la famille C691, dont la **C690** (même circuit et même module radio). Rapports : N26081405701E (CEM), N26081405703E (Bluetooth), N26081405704E (Wi-Fi 5 GHz), N26081405705E (exposition), N26081405706E (Wi-Fi 2,4 GHz), N26081405709E (sécurité EN IEC 62368-1). Les rapports complets (archive du 07/12/2026, environ 30 Mo) ne sont pas versionnés : à conserver dans le dossier technique.
- **RoHS** : certificat NTEK N26081405708E001 du 28/09/2026 (C691, C690 en modèle additionnel), EN IEC 63000 et IEC 62321.
- **Puissances maximales (PIRE)** : Wi-Fi 2,4 GHz 16,03 dBm ; Bluetooth 5,53 dBm ; Wi-Fi 5 GHz 12,92 dBm (canaux 36 à 48, 5 150 – 5 250 MHz).
- **Alimentation** : la caméra est donnée pour 5 V ⎓ 1 A (rapport de sécurité), ce qui confirme l'étiquette.
- **Adaptateur** VZ-0051000U (5 V 1 A) : certificats CE-LVD ZKS23005708 et CE-EMC SSP23080053C, rapport ErP DSP23080320-1 (règlement (UE) 2019/1782, niveau VI).
- **Restriction 5 GHz** : la bande 5 150 – 5 350 MHz est limitée à l'intérieur dans toute l'UE. La déclaration et le guide le mentionnent. La directive RED (article 10.10) demande aussi de l'indiquer sur l'emballage. Décision du dirigeant du 07/12/2026 : **pas de mention 5 GHz sur la boîte**. La caméra est vendue comme caméra d'intérieur, et la restriction figure dans le guide et la déclaration.
- **Fabricant** : LIZ INVEST SAS met le produit sur le marché sous la marque DAEWOO et est donc considérée comme fabricant (RED art. 14, GPSR art. 13). La déclaration ne cite ni l'usine ni le modèle d'origine (choix du 07/12/2026). Le lien IF505 = C690 reste dans le dossier technique : certificats et rapports NTEK, et attestation d'équivalence du fournisseur, à lui demander si elle n'a pas été fournie.

| Fichier | Contenu |
|---|---|
| `conformite/IF505_declaration_UE_conformite.pdf` | Déclaration UE de conformité, FR et EN |
| `conformite/IF505_declaration_UE_apercu.png` | Aperçu |
| `conformite/declaration.json` | Contenu de la déclaration |
| `conformite/Certificat_CE-RED_N26081405702E_C690.pdf` / `Certificat_RoHS_N26081405708E001_C690.pdf` | Certificats du laboratoire |
| `conformite/Adaptateur_VZ-0051000U_*.pdf` | Certificats CE et rapport ErP de l'adaptateur |

**Publication** : le PDF est dans les Fichiers Shopify (`DAEWOO_IF505_declaration_UE_conformite.pdf`, déposé le 07/12/2026) et listé sur la page « Déclarations de conformité UE » (`daewoo-security.fr/pages/declarations-conformite`), créée en brouillon le 07/12/2026. Le guide renvoie à cette adresse : la page doit être publiée avant la mise en vente de l'IF505. Si la déclaration change, remplacer le fichier Shopify (même nom) pour garder le lien.

Pour régénérer la déclaration :

```bash
python3 packaging/_moteur/declaration.py packaging/IF505
```

## Historique

- **Fichiers d'impression du guide (22/12/2026)** : images sans recompression JPEG, après le retour du fournisseur de l'EF503 sur des captures floues. Les 6 captures de l'application sont à remplacer par des captures haute définition (voir le README de l'EF503).
- **Guide v3 (11/12/2026)** : à la demande du fournisseur, le guide passe au format de son manuel TC690 (74 × 85 mm au lieu de A5), en livret de 32 pages condensé (16 FR + 16 EN), avec un QR code vers le guide A5 complet, mis en ligne (`guide_complet/`, daewoo-security.fr/guide-if505).
- **Boîte v4 (11/12/2026)** : fiche technique au dos, cadence corrigée à 15 i/s au lieu de 25 i/s. Le guide ne cite pas de cadence : il ne change pas.
- **Cybersécurité (08/12/2026)** : exigence EN 18031 (règlement délégué (UE) 2022/30) identifiée comme manquante ; rapport demandé au fournisseur. La déclaration DoC-IF505-01 sera remplacée à réception.
- **Support d’angle (08/12/2026)** : notice de l’accessoire créée dans `packaging/SUPIF505/` (70 × 85 mm, 8 pages, prête à imprimer).
- **Guide v2 définitif (07/12/2026)** : adresse de la déclaration complète ajoutée, texte noir en noir seul dans le fichier d'impression, dossier fournisseur créé. Reliure validée par le dirigeant : un seul livret de 24 pages (couverture anglaise au milieu, comme le W512MW).
- **Déclaration UE (07/12/2026, mise à jour)** : retrait du nom de l'usine et du modèle d'origine ; seule LIZ INVEST SAS figure comme fabricant.
- **Guide v2 et déclaration UE (07/12/2026)** : déclaration complétée d'après les certificats CE et RoHS de la C690 (normes, puissances, Wi-Fi 5 GHz avec restriction à l'intérieur) ; reset reformulé selon le fournisseur ; PDF d'impression généré.
- **Guide v1 (06/12/2026)** : première version du guide d'installation rapide FR/EN, en brouillon (déclaration de conformité à compléter).
- **Étiquette v2 (06/12/2026)** : ajout du QR code de l'application (8 mm, en bas à droite, option `qr_position: "bas"`) ; l'importateur passe sur trois lignes.
- **Étiquette v1 (06/12/2026)** : première version de l'étiquette produit, 40 × 30 mm, sans QR code ni avertissement ; alimentation DC 5 V 1 A, lot 2701DS.
- **v3 (02/12/2026)** : 5 GHz retiré (Wi-Fi 2,4 GHz seul) ; « véhicule » retiré de la détection ; au dos, EAN à demi-hauteur et encart blanc de même taille pour le numéro de série (options `ean_hauteur: 0.5` et `emplacement_numero_serie: true`).
- **v2 (01/12/2026)** : réponses du fournisseur intégrées, nouveau gabarit avec patte de collage.

## Régénérer

```bash
python3 packaging/_moteur/construire.py packaging/IF505
```
