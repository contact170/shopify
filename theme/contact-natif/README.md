# Page « Nous contacter » en code natif

Remplace l'iframe Lovable (`formulairecontact.lovable.app`) de la page
`/pages/nous-contacter` par une section Shopify native, sans rien perdre du
parcours : demande → réponse IA immédiate → transmission à l'équipe.

Mis en place le 28/11/2026 dans le thème **« Contact natif 28112026 (Claude) »**
(non publié à cette date).

## Pourquoi

- Le texte, le titre H1 et les données structurées sont rendus par Shopify :
  Google les lit directement, en haut de page.
- Plus de cadre vide de 1 200 à 1 400 px au chargement, plus d'application
  React chargée depuis un autre domaine.
- La page Lovable est passée en `noindex` pour éviter un doublon sur un domaine
  tiers.

## Ce qui reste chez Lovable (projet « Formulaire de contact Site internet »)

La page appelle toujours ce service, qui garde les clés secrètes :

| Appel | Rôle |
| --- | --- |
| `POST /api/public/contact` avec `action: "answer"` | Réponse IA (aucun email envoyé) |
| `POST /api/public/contact` | Envoi de l'email à contact@ ou support@ selon le type |
| `POST /api/public/agent-chat` | Agent technique (Chatbase) |

Les photos et factures sont envoyées directement dans le stockage Supabase du
projet (bucket privé `contact-invoices`, clé publique « anon » dans les réglages
de la section). Le service Lovable autorise les appels depuis
`daewoo-security.fr`, `www.daewoo-security.fr`, `daewoo-security.myshopify.com`
et `*.shopifypreview.com` (fichier `src/lib/cors.ts` du projet Lovable).

## Fichiers du thème

- `sections/daewoo-contact.liquid` : structure, réglages modifiables dans
  l'éditeur (textes, centrales, réassurance, coordonnées), JSON-LD `ContactPage`.
- `assets/daewoo-contact.css` : styles, basés sur les couleurs et polices du thème.
- `assets/daewoo-contact.js` : logique du formulaire (JavaScript natif, sans
  dépendance).
- `snippets/daewoo-contact-icon.liquid` : icônes SVG.
- `snippets/daewoo-contact-qr.liquid` : QR code WhatsApp (06 60 89 74 83).
- `templates/page.contact-form.json` : section `daewoo_contact` en premier,
  ancienne section iframe `custom_liquid_aNXfzH` **désactivée** (pas supprimée).

Ce dossier est une copie de référence ; la version qui fait foi est celle du thème.

## Revenir à l'iframe

Dans l'éditeur de thème, modèle de page « contact-form » : masquer la section
« Contact Daewoo (natif) » et réafficher la section « Liquid personnalisé ».

## Différences avec la version Lovable

- La réponse IA est **affichée** à l'étape 2 (la version Lovable la calculait
  sans jamais l'afficher).
- Photos acceptées : JPG et PNG uniquement (le stockage refuse le WebP, que
  l'ancienne version proposait à tort).
- Champ piège anti-robots, messages d'erreur par champ, navigation clavier et
  annonces pour lecteurs d'écran.
