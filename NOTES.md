# NOTES — site MUN'int

## Comment ça marche
- Le modèle de la page est `src/template.html`. Les données (liens, simulations, guides, bureau, photos) sont en haut de `src/build.py`.
- Pour fabriquer la page : `python3 src/build.py`, qui écrit `site/index.html`.
- Publication : un envoi sur `main` publie le dossier `site/` sur GitHub Pages (`.github/workflows/pages.yml`), sur https://munint.fr
- Les sauvegardes sont dans `sauvegardes/AAAA-MM-JJ/`, une avant chaque grosse modif.
- Les aperçus Playwright (pc et téléphone) sont dans `apercus/`.
- Règle : branche, pull request et fusion dans main. Depuis le 06/12, on met en ligne directement à la fin, sans redemander, après avoir tout revérifié.

## Décisions
- 05/12/2026 : on retire du site public ce qui était vide (palmarès Cuba, anciens bureaux, étiquettes « à fournir »). Ces blocs sont dans `sauvegardes/2026-12-05/template.html`.
- 06/12/2026 : refonte sur la DA des guides d'étude (papier crème, bordeaux, violet, titres droits, polices mélangées dans une phrase, éléments qui débordent). Plus d'italique Playfair.
- 06/12/2026 : l'accueil tient en un seul écran. Pas de bloc « prochain MUN » : une notification sera ajoutée quand il y aura un événement.
- 06/12/2026 : contacts, dans cet ordre : WhatsApp, Instagram, e-mail (un bouton chacun).
- 06/12/2026 : logo couleur sur fond blanc partout, onglet du navigateur compris (`img/favicon.png`).
- 06/12/2026 : aucune phrase de remplissage et aucune statistique sur le club. On en ajoute seulement si on le demande.
- 06/12/2026 : la page « Le club » devient « Qu'est-ce qu'un MUN ? » (le concept, pas le club), avec 3 onglets : classique, procès, crise.
- 06/12/2026 : la page Activités est supprimée.
- 06/12/2026 : Simulations = galerie d'affiches uniforme (clic = affiche en grand).
- 06/12/2026 : espace de lecture des guides (G20, Truman) avec zoom, plein écran et PDF. Les pages sont en WebP dans `site/guides/`.

## Ce qui est en ligne
- https://munint.fr (HTTPS activé), version refaite du 06/12.
- Nom de domaine munint.fr acheté chez OVH le 06/12 (commande #265890727, renouvellement en déc. 2027 à 7,79 € HT). Fichier site/CNAME = munint.fr.

## Reste à faire
- Notification du prochain événement quand il y en aura un.
- Photos du bureau : Tymor, Emrick.
- GoatCounter (il faut créer le compte). Les boutons ont déjà leur `data-track`.
- Référencement : sitemap, robots, image de partage 1200x630, schema.org, Search Console.
