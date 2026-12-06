# NOTES — site MUN'int

## Comment ça marche
- Le modèle de la page est `src/template.html`. Les données (liens, bureau, photos, citations) sont en haut de `src/build.py`.
- Pour fabriquer la page : `python3 src/build.py`, qui écrit `site/index.html`.
- Publication : un envoi sur `main` publie le dossier `site/` sur GitHub Pages (`.github/workflows/pages.yml`).
- Les sauvegardes sont dans `sauvegardes/AAAA-MM-JJ/`, une avant chaque grosse modif.
- Règle : on montre une maquette, on attend le « ok », puis branche, pull request et fusion dans main.

## Décisions
- 05/12/2026 : il n'y a pas d'événement à venir. L'accueil affiche « Entre deux séances · Prochaine simulation bientôt annoncée », sans compte à rebours.
- 05/12/2026 : le procès Truman (19/11) passe dans les simulations passées (n° 03).
- 05/12/2026 : on retire du site public ce qui était vide (palmarès Cuba, anciens bureaux, étiquettes « à fournir »). Ces blocs sont dans `sauvegardes/2026-12-05/template.html`.
- Les boutons Instagram, WhatsApp et BDE restent masqués tant que leur lien est vide dans `build.py` (LIENS).

## Ce qui est en ligne
- Depuis le 06/12 : la version « sans événement à venir » (PR n° 1), sur https://tymorbougarras.github.io/mun-int/
- Nom de domaine munint.fr acheté chez OVH le 06/12 (commande #265890727, renouvellement en déc. 2027 à 7,79 € HT). Fichier site/CNAME = munint.fr.

## Reste à faire
- L'événement organisé après Truman (nom, date, chiffres) est à ajouter.
- Liens : Instagram, WhatsApp, page BDE.
- Palmarès Cuba, affiche Truman, photos (Tymor, Emrick), citations du bureau.
- 06/12 : DNS OVH faits (4 A GitHub sur @ et CNAME www vers tymorbougarras.github.io, anciens A 213.186.33.5 et TXT « 3|welcome » supprimés). Custom domain munint.fr enregistré dans GitHub. Il reste à attendre « DNS check successful », puis cocher « Enforce HTTPS ».
- Référencement (sitemap, robots, balises de partage, schema.org, Search Console) et GoatCounter.
