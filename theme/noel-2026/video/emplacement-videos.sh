# Emplacement des vidéos Moast dans sections/pack-gamme.liquid (01/12/2026).
# Script exécuté avec theme_bash sur la copie « Vidéos Offre de Noël 01122026 (Claude) ».
# Le libellé de l'option « galerie » a ensuite été raccourci (50 caractères maximum) :
# « Sous les photos (mobile : après l’achat) ».
# Le test sur product.pack-gamme.json (videos_place = galerie) a été annulé : les autres packs restent sur « bas ».

f=sections/pack-gamme.liquid
grep -c 'class="pv-hero__grille"' $f
grep -c '<div class="pv-hero__galeries">' $f
grep -c '<div class="pv-hero__achat">' $f
awk '
/^      <div class="pv-hero__grille">$/ {
  print "      {%- comment -%} Vidéos Moast : préparées une seule fois, affichées sous la galerie (réglage « galerie ») ou sous la description (« bas »). Moast range les vidéos associées au produit dans le métachamp moast.schema : sans lui, rien ne s’affiche. {%- endcomment -%}"
  print "      {%- liquid"
  print "        assign pk_apps = section.blocks | where: \047type\047, \047@app\047"
  print "        assign pk_videos_packs = section.settings.videos_packs | downcase | remove: \047 \047 | split: \047,\047"
  print "        assign pk_vid_ok = false"
  print "        if pk_apps.size > 0 and pk_videos_packs contains pk_code and product.metafields.moast.schema != blank"
  print "          assign pk_vid_ok = true"
  print "        endif"
  print "        assign pk_vid_haut = false"
  print "        if pk_vid_ok and section.settings.videos_place == \047galerie\047"
  print "          assign pk_vid_haut = true"
  print "        endif"
  print "      -%}"
  print "      {%- if pk_vid_ok -%}"
  print "        {%- capture pk_videos_html -%}"
  print "        <div class=\"pk-videos\">"
  print "          {%- if section.settings.videos_titre != blank -%}<h2 class=\"pk-videos__titre\">{{ section.settings.videos_titre }}</h2>{%- endif -%}"
  print "          {%- if section.settings.videos_texte != blank -%}<p class=\"pk-videos__texte\">{{ section.settings.videos_texte }}</p>{%- endif -%}"
  print "          <div class=\"pk-videos__liste\">"
  print "            {%- for block in pk_apps -%}"
  print "              {% render block %}"
  print "            {%- endfor -%}"
  print "          </div>"
  print "        </div>"
  print "        {%- endcapture -%}"
  print "      {%- endif -%}"
  print "      <div class=\"pv-hero__grille{% if pk_vid_haut %} pv-hero__grille--vid{% endif %}\">"
  next
}
/^        <div class="pv-hero__galeries">$/ {
  print "        {%- if pk_vid_haut -%}<div class=\"pv-hero__gauche\">{%- endif -%}"
  print
  next
}
/^        <div class="pv-hero__achat">$/ {
  print "        {%- if pk_vid_haut -%}<div class=\"pv-hero__videos\">{{ pk_videos_html }}</div></div>{%- endif -%}"
  print
  next
}
/Vidéos \(bloc d.application, ex\. Moast\)/ { saute = 1
  print "        {%- comment -%} Vidéos Moast à l’emplacement « bas » (préparées avant la grille) {%- endcomment -%}"
  print "        {%- if pk_vid_ok and pk_vid_haut == false -%}{{ pk_videos_html }}{%- endif -%}"
  next
}
saute == 1 { if ($0 ~ /^        \{%- endif -%\}$/) saute = 0
  next
}
/^      \.pv-hero__bas\{grid-area:bas;\}$/ {
  print
  print "      .pv-hero__gauche{grid-area:galerie;min-width:0;}"
  print "      .pv-hero__grille--vid .pv-hero__galeries{position:static;}"
  print "      .pv-hero__videos .pk-videos{margin-top:32px;}"
  next
}
/^    \.pk-videos__liste\{margin-top:16px;\}$/ {
  print
  print "    /* Vidéos sous la galerie : sur mobile, elles passent juste après le bloc d’achat */"
  print "    @media (max-width:989px){"
  print "      .pv-hero__grille--vid{display:flex;flex-direction:column;}"
  print "      .pv-hero__grille--vid > *{min-width:0;}"
  print "      .pv-hero__grille--vid .pv-hero__gauche{display:contents;}"
  print "      .pv-hero__grille--vid .pv-hero__tete{order:1;}"
  print "      .pv-hero__grille--vid .pv-hero__galeries{order:2;}"
  print "      .pv-hero__grille--vid .pv-hero__achat{order:3;}"
  print "      .pv-hero__grille--vid .pv-hero__videos{order:4;}"
  print "      .pv-hero__grille--vid .pv-hero__bas{order:5;}"
  print "    }"
  next
}
/"id": "videos_packs"/ {
  sub(/ess, psi, vdu, pan, vds, pdu" \}$/, "ess, psi, vdu, pan, vds, pdu, ult\" },")
  print
  print "    { \"type\": \"select\", \"id\": \"videos_place\", \"label\": \"Emplacement des vidéos\", \"options\": [ { \"value\": \"bas\", \"label\": \"Sous la description du pack\" }, { \"value\": \"galerie\", \"label\": \"Sous les photos (ordinateur), après l’achat (mobile)\" } ], \"default\": \"bas\" }"
  next
}
{ print }
' $f > pk.tmp && mv pk.tmp $f
echo "--- contrôles"
grep -c "pk_videos_html" $f
grep -n "pv-hero__gauche\|pv-hero__videos\|videos_place\|pk_vid_haut == false" $f | cut -c1-150
grep -c "Vidéos (bloc d'application" $f
for t in templates/product.pack-ultime.json templates/product.pack-gamme.json
do
  hdr=$(awk '/^\{/{exit} {print}' $t)
  if [ "$t" = "templates/product.pack-ultime.json" ]
  then
    body=$(awk '/^\{/{f=1} f' $t | jq --arg titre "L'Offre de Noël en vidéo" --arg texte "Le pack et ses équipements, expliqués en quelques secondes." '.sections.main.settings.videos_packs = "ult" | .sections.main.settings.videos_place = "galerie" | .sections.main.settings.videos_titre = $titre | .sections.main.settings.videos_texte = $texte')
  else
    body=$(awk '/^\{/{f=1} f' $t | jq '.sections.main.settings.videos_place = "galerie"')
  fi
  printf '%s\n%s\n' "$hdr" "$body" > $t
  echo "$t" && awk '/^\{/{f=1} f' $t | jq -c '.sections.main.settings'
done
