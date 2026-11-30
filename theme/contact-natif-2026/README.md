# Formulaire de contact natif (copie du 30/11/2026)

Formulaire « Nous contacter » en code natif Shopify, créé le 28/11 dans une
autre session (copie de thème « Contact natif 28112026 (Claude) »,
210237522260), jamais publié jusqu'ici. Il remplace l'iframe Lovable
(formulairecontact.lovable.app) de la page `/pages/nous-contacter` (gabarit
`page.contact-form`), tout en appelant le même service pour la réponse IA,
l'agent technique et l'envoi de l'e-mail, et Supabase pour les pièces jointes.

Fichiers (identiques à la copie « Contact natif », sommes MD5 vérifiées) :
- `assets/daewoo-contact.css`, `assets/daewoo-contact.js`
- `sections/daewoo-contact.liquid`
- `snippets/daewoo-contact-icon.liquid`, `snippets/daewoo-contact-qr.liquid`
- `templates/page.contact-form.json` : section `daewoo_contact` ajoutée,
  ancienne iframe (`custom_liquid_aNXfzH`) désactivée. Dans cette copie du
  dépôt, la clé publique Supabase (rôle « anon ») est masquée.

Intégré le 30/11 dans « Prolongation BF 1er déc 9h 30112026 (Claude) »
(210354078036).
