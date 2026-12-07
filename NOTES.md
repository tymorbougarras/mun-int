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
- Bureau : photos du trombinoscope, accord des 7 membres pour leur photo. Premier rang : Lou, Tymor (au milieu), Mathieu ; sur téléphone : Tymor et Mathieu, puis Lou et Violette ; les autres en dessous. Tymor est présenté comme les autres. Portrait détouré dans une arche bordeaux-violet identique pour tous (la tête dépasse), plaque encadrée champagne qui chevauche le bas de l'arche (cache la coupe des photos) : prénom en grand, nom, petit losange, rôle en bordeaux ; « Co-fondateur/Co-fondatrice » en étiquette dorée posée sur la plaque. Fond : carte du monde en points très discrète (`img/carte-points.svg`, et `carte-points-clair.svg` dans l'en-tête), générée depuis world-atlas ; le haut de la bande est arrondi en arche sur l'en-tête sombre. Photos : même filtre chaud, contraste et netteté appliqués aux 7 (originaux dans `sauvegardes/2026-12-07/bureau/`).
- Mandats du bureau : liste `BUREAUX` dans `src/build.py`, du plus récent au plus ancien ; la page s'ouvre sur le premier. Bureau actuel : janvier – décembre 2026. Pour le bureau suivant (année scolaire), ajouter un dict en tête de liste avec ses membres et sa période ; les boutons de choix de mandat (data-track `bureau-mandat-<id>`) n'apparaissent qu'à partir de deux mandats.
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

- Accueil (maquette) : logo et titre forment un seul bloc. Le logo est à gauche du titre MUN'INT et de la phrase, un peu plus haut que le texte ; les boutons sont en dessous. Sur téléphone, le logo est à côté de MUN'INT et la phrase passe dessous sur toute la largeur. Idée du logo en pancarte au milieu des affiches testée puis refusée : elle casse la dynamique des pancartes.

- Accueil : toutes les affiches des simulations sont dans les pancartes (la plus récente devant). Deux petits boutons ronds discrets sous les pancartes les font tourner (data-track `accueil-affiche-prec` / `-suiv`). Cliquer une pancarte ouvre Simulations directement sur cette simulation (ancre `sim-<n°>`). Phrase d'accroche en blanc et champagne uniquement ; effets du logo ralentis (reflet 13 s, flottement 15 s).

- Changement de langue : même mouvement que le changement de page (deux volets qui se rejoignent, trait néon, 1,1 s), mais quand les volets se rejoignent ils forment le drapeau de la langue choisie en plein écran (Union Jack pour EN, tricolore pour FR), légèrement assombri. Images étirables : `img/transition-fr.svg`, `img/transition-gb.svg`. Le logo du club n'apparaît pas pendant cette transition. Le texte change pendant que l'écran est couvert. Désactivée si l'utilisateur a demandé moins d'animations. Suivi : `langue-fr`, `langue-en`.
- Easter egg du bandeau des pays (accueil) : 130 pays actuels et historiques (la fiche n'indique un statut que pour les pays qui n'existent plus, avec leurs dates), listés avec leurs fun facts (FR et EN, date) dans `src/pays.py`. Les drapeaux du bandeau viennent d'une seule image `img/drapeaux-sprite.webp` (77 Ko) : après avoir ajouté un pays, lancer `python3 src/sprite.py` puis `python3 src/build.py`. Drapeaux actuels : flag-icons (MIT) ; drapeaux historiques dessinés à la main : su, ddr, vns, yu, texas, rau, zanzibar, sealand, austria-hungary, prusse, hawaii, venise, grande-colombie. Le bandeau se glisse à la souris ou au doigt (on peut le lancer dans l'autre sens, il repart ensuite vers la gauche). Chaque clic fait sautiller le drapeau avec quelques étincelles ; au 7e clic rapide, une fiche fun fact s'ouvre au-dessus du drapeau, avec un compteur des fun facts découverts (non gardé : il repart de zéro à chaque visite). Suivi : `easter-<code>`, `easter-scratch`, `easter-fermer`.
- Performance : la barre de progression écrivait une variable CSS sur `<body>` à chaque défilement, ce qui recalculait le style de toute la page (cause principale des lenteurs, surtout sur le bureau). Elle écrit maintenant sur la barre seule. Le halo du logo n'utilise plus de filtre flou animé. Ne jamais poser de variable CSS animée sur `body` ou `html`.

## À vérifier avant la mise en ligne
- Page bureau plus lourde et qui semble buguer depuis la refonte : cause principale trouvée et corrigée (barre de progression, voir Performance). Check complet refait avant le déploiement du 7 décembre 2026 : rien à signaler.

## GitHub Pages et visibilité du dépôt
- Le dépôt doit rester **public** : avec un compte GitHub gratuit, Pages ne marche que sur un dépôt public. Le passer en privé désactive le site (arrivé le 7 décembre 2026, réparé en réactivant Pages : source « GitHub Actions », domaine munint.fr, puis relance du workflow).
- Tout ce qui arrive sur `main` dans `site/` part en ligne automatiquement. Les collaborateurs travaillent de préférence sur une branche, avec une pull request validée avant `main`.
- Logo de l'accueil : sa taille dépend de celle du titre MUN'INT (variable `--T` sur `.hero`, facteur `--K`), pour garder les mêmes proportions sur tous les écrans. Sur téléphone, facteur plus petit faute de place.
- Easter egg : à chaque clic, le drapeau sautille sur place, de plus en plus haut (une copie posée au-dessus de la page, pour ne pas être coupée par la bande ; chaque saut repart de la position actuelle). Au 7e clic rapide, la fiche s'ouvre avec son propre drapeau ; plus d'envol du drapeau vers la fiche (retiré à la demande du club).
- Adresses propres : chaque page a sa propre adresse (munint.fr/bureau/, /contact/, /simulations/, /mun-proces/…). `src/build.py` crée un dossier par page dans `site/` avec une copie de la page et `<base href="../">` (la racine a `<base href="./">`, et `site/404.html` a `<base href="/">`). Le routeur JS lit le chemin ; les anciens liens `#bureau` redirigent vers `/bureau/`. Ne jamais modifier ces dossiers à la main : ils sont régénérés à chaque build.
- Déploiement : `cancel-in-progress: false` dans `pages.yml`, pour qu'une nouvelle mise en ligne n'interrompe pas celle en cours.
- Easter egg Timothée (bureau) : chaque clic sur sa photo la fait gigoter un peu plus ; au 15e clic rapide (moins de 1,5 s entre deux clics), des bonbons en papillote aux couleurs du club tombent de lui en s'éparpillant à gauche et à droite, s'écrasent au sol un peu partout sous les cartes, puis disparaissent après quelques secondes (chaque bonbon n'est créé qu'au moment où il tombe) (clin d'œil à une simulation). Suivi : `easter-timothee`.
- Affiches de l'accueil : déplacements uniquement en `transform` (plus fluide), affiche de derrière assombrie par un voile au lieu d'un filtre. Un clic sur une affiche de côté la fait passer devant ; un clic sur celle de devant ouvre les simulations à son niveau. Rotation automatique douce toutes les 6 s, en pause au survol, pendant 12 s après un clic, hors de l'écran ou si l'utilisateur a demandé moins d'animations.
- Easter egg Lou (bureau) : au 15e clic rapide sur sa photo, l'écran s'assombrit, des éclairs tombent sur elle avec des flashs et la page tremble, puis sa photo est remplacée par sa version du trombinoscope (`img/bureau-lou-2.webp`, tirée du PDF « Trombinoscope MUN-INT », copie dans `sauvegardes/2026-12-07b/`). Elle redevient normale au bout de 10 secondes, ou dès qu'on quitte la page du bureau, et on peut recommencer. Suivi : `easter-lou`.
- Mémoire : aucun easter egg n'est gardé d'une visite à l'autre. Lou redevient normale et le compteur de fun facts repart de zéro dès qu'on recharge ou quitte le site (les anciennes clés `munint-faits` et `munint-faits2` sont effacées au chargement). Seul le choix de la langue reste mémorisé.
- Easter egg Emrick (bureau) : au 15e clic rapide sur sa photo, une malette lui tombe dans la main et une trottinette aux couleurs du club (SVG `.trot`) arrive sous lui ; il jette un œil vers la sortie, prend un petit élan et file en accélérant hors de l'écran (vers le bord le plus proche) ; 10 secondes après il revient en trottinette en freinant, se retourne, range trottinette et malette. Tout se remet en place s'il quitte la page du bureau ou si on fait vraiment défiler (plus de 80 px : un tap sur téléphone fait parfois bouger la page d'un pixel, ce qui annulait tout avant). Suivi : `easter-emrick`.
- Pas de sélection de texte sur le site (`user-select:none` sur body, sauf champs de saisie), pas de rectangle bleu au toucher (`-webkit-tap-highlight-color:transparent`), pas de contour au clic souris (`:focus:not(:focus-visible)`) ; le contour reste au clavier pour l'accessibilité.
- Easter egg Vincent (simulations, ligne « Mention honorable » de la séance n°01) : chaque clic fait trembler la ligne et sortir quelques paillettes ; au 15e clic rapide, il apparaît en fée rose (corps, ailes qui battent, chapeau pointu, baguette étoilée ; tête = sa photo #OPENTOWORK, `img/vincent-fee.webp`, source dans `sauvegardes/2026-12-07b/`) et virevolte à travers l'écran en semant des paillettes roses et dorées, puis s'envole par le haut (6,5 s). Suivi : `easter-vincent`.
- Easter egg Violette (bureau) : 15 clics rapides sur sa photo → elle apparaît en costard bordeaux (`img/bureau-violette-2.webp`, tirée de l'affiche « Bureau exécutif », source `sauvegardes/2026-12-07b/MUNINT_Grid_Post.pdf`), se transforme dans un nuage de fumée (gris mauve et bordeaux, avec des étincelles dorées ; calque `.fum-l` fixe avec `contain:strict` pour ne pas élargir la page sur téléphone), se lève en dépassant de son cadre et lance 14 bonbons en cloche vers Timothée, qui sursaute à chaque bonbon attrapé ; au bout de 10 s elle se rassoit dans une nouvelle bouffée de fumée et sa photo normale revient (tout de suite si on quitte la page du bureau). Sur téléphone, Timothée est plus bas : les bonbons partent vers le bas de l'écran. Suivi : `easter-violette`.
