# Précommande Élite (30/11/2026)

Contacteur WDS502Z en réassort (600 attendus entre le 10 et le 12 décembre).
Les packs Élite et le WDS502Z restent en vente avec une expédition entre le 15
et le 20 décembre.

- `snippets/dw-dispo-popup.liquid` : fenêtre de confirmation avant l'ajout au
  panier. Elle reprend les métachamps `custom.dispo_titre` et
  `custom.dispo_texte`, et ne s'affiche que si `custom.dispo_popup` est activé
  sur le produit. Rendue dans `layout/theme.liquid`, juste sous
  `dw-dispo-message` :
  `{%- if request.page_type == 'product' -%}{%- render 'dw-dispo-popup' -%}{%- endif -%}`
- Copie de thème : « Précommande Élite 30112026 (Claude) » (210350899540).
- Pour retirer la fenêtre d'un produit : désactiver son métachamp
  « Disponibilité – confirmation avant ajout au panier ».
