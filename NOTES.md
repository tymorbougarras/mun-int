# NOTES — site MUN'int

## Comment ça marche
- Le modèle de la page est `src/template.html`. Les données (liens, simulations, prochaine simulation, study guides, bureau, drapeaux) sont en haut de `src/build.py`.
- Pour fabriquer la page : `python3 src/build.py`, qui écrit `site/index.html`.
- Publication : un envoi sur `main` publie le dossier `site/` sur GitHub Pages (`.github/workflows/pages.yml`), sur https://munint.fr
  - Si la publication échoue avec « Deployment failed, try again later », c'est GitHub : relancer le workflow à la main (workflow_dispatch), pas « re-run » (il bute sur un artefact en double).
- Les sauvegardes sont dans `sauvegardes/AAAA-MM-JJ/`, une avant chaque grosse modif.
- Les aperçus Playwright (pc, tablette, téléphone, petit téléphone) sont dans `apercus/`.
- Règle : branche, pull request et fusion dans main. On met en ligne directement à la fin, sans redemander, après avoir tout revérifié (téléphone compris).

## Pour annoncer une simulation
- Dans `src/build.py`, remplir `PROCHAINE` (format, titre, date, heure, salle, affiche, study guide, description). L'onglet « Prochaine simulation » n'est plus grisé et affiche la fiche.
- Après la séance : la passer dans `SIMULATIONS` et remettre `PROCHAINE = None`.
- Palmarès : 10e champ de chaque simulation dans `SIMULATIONS`, une liste de (type « b » Best Delegate, médaille dorée, ou « m » mention, médaille violette, prénom, nom, délégation ou rôle, drapeau). Seules les lignes présentes s'affichent.

## Décisions
- Style : DA des study guides (papier crème, bordeaux, violet). Plus de mauve clair : la couleur d'accent est champagne (`--lil: #e8d6ae`).
- Polices : Anton (grands titres) et Inter (tout le reste). Plus de Playfair nulle part (Tymor ne l'aime pas).
- Une seule police par phrase. Pas de petits textes au-dessus des titres, pas de petites capitales espacées, pas de phrases de remplissage, pas de statistiques.
- On écrit « study guide », même en français.
- Accueil en un seul écran, logo « autocollant » des study guides en grand, bandeau de drapeaux encadrés.
- Logo : version autocollant propre de l'affiche Canva (`img/logo-club.webp`), partout (barre, pied de page, transition, onglet du navigateur). Accueil : grand logo sans cadre, en relief, avec halo bordeaux/violet, reflet qui passe et inclinaison qui suit la souris.
- Contacts, dans cet ordre : WhatsApp (aussi en haut de chaque page), Instagram, e-mail. Page contact : cartes arrondies (titres en Inter, pas en Playfair) et encadré « Première fois ? » en 3 étapes.
- « Qu'est-ce qu'un MUN ? » : le concept, pas le club. Schéma de l'hémicycle en intro, 3 grandes cartes de format avec pictogrammes, sommaire à gauche (icônes) et bouton « Suivant » au bas de chaque partie, déroulé en frise. 3 onglets (classique, procès, crise), chacun avec des sous-onglets (déroulé, motions, phrases, objections, directives…), tirés des study guides.
- Le club n'a encore fait aucun vrai MUN de crise : G20 et Cuba sont des MUN classiques sur un sujet de crise. Ne pas dire que les directives passent par Discord.
- Pas de page Activités, pas de page Study guides (on y accède par Simulations et par la page MUN).
- Aucun lien avec le CINUP.
- Bureau : photos du trombinoscope, accord des 7 membres pour leur photo. Premier rang : Lou, Tymor (au milieu), Mathieu ; sur téléphone : Tymor et Mathieu, puis Lou et Violette ; les autres en dessous. Le rôle est mis en avant, pas de nom d'école. Présentation épurée : portrait détouré dans une arche bordeaux-violet identique pour tous (la tête dépasse un peu), rôle, nom et mention en texte simple dessous, sans cadre ni logo.
- Pas de planning minuté ni de durée de séance, jamais de nombre de personnes par rôle.
- Menu : « Prochaine simulation » en dernier, séparé par un trait (ordinateur, téléphone, pied de page).
- Boutons WhatsApp / Instagram doux : fond léger et cadre coloré, pas d'aplat vif. Logos de contact sans cercle.
- Animations lentes ; transition de page : bordeaux depuis la gauche, violet depuis la droite, trait néon blanc et logo (1,1 s).
- Coins arrondis partout.
- Mentions légales : club du BDE, adresse de l'école, directeur de la publication Tymor Bougarras.

## Ce qui est en ligne
- https://munint.fr (HTTPS activé).
- Nom de domaine munint.fr acheté chez OVH le 06/12 (commande #265890727, renouvellement en déc. 2027 à 7,79 € HT). Fichier site/CNAME = munint.fr.

## Reste à faire
- Noms de famille des Best Delegate et mentions honorables (champ nom vide dans `SIMULATIONS`, Tymor les donnera).
- GoatCounter (il faut créer le compte). Les boutons ont déjà leur `data-track`. Quand il sera installé, mettre à jour les mentions légales (elles disent aujourd'hui « aucun outil de mesure d'audience »).
- Référencement : sitemap, robots, image de partage 1200x630, schema.org, Search Console.
