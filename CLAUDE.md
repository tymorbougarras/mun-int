# MUN'int : tout sur le site et le projet

Ce fichier dit tout ce qu'il faut savoir pour reprendre le travail sur le site du club : ce qu'est le club, comment le site est fabriqué et mis en ligne, les règles de travail, les choix de design, les easter eggs, et l'historique de ce qui s'est passé. `NOTES.md` reste le journal détaillé des décisions ; ce fichier en est la version complète et ordonnée.

---

## 1. Le club

- **MUN'int** : club de Model United Nations (simulations de l'ONU) de **Télécom SudParis** et **IMT Business School** (campus d'Évry, Institut Polytechnique de Paris). C'est un club du BDE.
- **Site** : https://munint.fr
- **Contacts** (toujours dans cet ordre : WhatsApp, Instagram, e-mail) :
  - WhatsApp (communauté du club) : https://chat.whatsapp.com/INtJv0gZZjO2z2oIX1DgmT
  - Instagram : https://www.instagram.com/modelun_int/ (@modelun_int)
  - E-mail : modelunitednationsint@gmail.com
- **Directeur de la publication** (mentions légales) : Tymor Bougarras, président.
- Aucun lien avec le CINUP (ne jamais le mentionner).

### Bureau 2026 (mandat janvier – décembre 2026)
| Rôle | Prénom Nom | Photo (`site/img/`) | Mention |
|---|---|---|---|
| Président | Tymor Bougarras | `bureau-tymor.webp` | Co-fondateur |
| Vice-président | Mathieu Viala | `bureau-mathieu.webp` | |
| Vice-présidente | Lou Dixneuf | `bureau-lou.webp` | Co-fondatrice |
| Trésorière | Violette Milian | `bureau-violette.webp` | |
| Secrétaire générale | Timothée Truong | `bureau-timothee.webp` | |
| Responsable communication | Emrick Rakotomahefason | `bureau-emrick.webp` | |
| Responsable événementiel | Marwa Ouaboun | `bureau-marwa.webp` | |

Les 7 ont donné leur accord pour leur photo (tirées du trombinoscope). Tymor est présenté comme les autres.

### Simulations passées (de la plus récente à la plus ancienne)
| N° | Format | Sujet | Date | Horaire | Salle | Palmarès |
|---|---|---|---|---|---|---|
| 04 | Classique · G20 | La crise financière de 2008 | jeu. 3 déc. 2026 | 18h – 20h | Amphi 10 | Best Delegate : Zeinab (Japon) ; mention : Timothé (États-Unis) |
| 03 | Procès historique | Le procès de Harry Truman | jeu. 19 nov. 2026 | 17h30 – 19h | Amphi 10 | Best Delegate : Ruben (accusé) ; mentions : Emrick, Guillermo (procureurs) |
| 02 | Classique · ONU | La crise des missiles de Cuba | mer. 14 oct. 2026 | 17h – 19h | Amphi 11 | Best Delegate : Ruben (États-Unis) ; mentions : Alexandre (Corée du Nord), Inio (Yougoslavie) |
| 01 | Débat | Le trafic d'armes illégales | mer. 25 mars 2026 | 19h30 – 22h | J006 | Best Delegate : Alexandre (Corée du Nord) ; mention : Vincent (France) |

- Study guides : G20 (31 pages, `site/docs/guide-g20-crise-2008.pdf`, 18 Mo) et Truman (47 pages, `site/docs/guide-proces-truman.pdf`, 11 Mo).
- Le club n'a encore fait **aucun vrai MUN de crise** : G20 et Cuba sont des MUN classiques sur un sujet de crise. Ne jamais dire que les directives passent par Discord.
- Aucune prochaine simulation n'est programmée (`PROCHAINE = None`).

---

## 2. Comment le site est fabriqué

Site statique, sans framework. Tout le HTML, le CSS et le JS sont dans un seul modèle.

```
src/template.html   modèle unique (CSS + HTML de toutes les pages + JS), ~1750 lignes
src/build.py        DONNÉES en haut (liens, simulations, prochaine, guides, bureau) + fabrication
src/panel_pays.py   délégations du MUN Panel (pays, organisations, lobbys, rôles), noms FR/EN
src/pays.py         130 pays du bandeau d'accueil + fun facts FR/EN (+ STATUT des pays disparus)
src/sprite.py       fabrique img/drapeaux-sprite.webp à partir de img/drapeaux/
site/               le site publié (généré : ne pas modifier les HTML à la main)
tests/              scripts Playwright de vérification (voir §6)
apercus/            captures Playwright de toutes les pages (régénérées par la vérification complète)
maquette/           anciennes captures de maquettes
sauvegardes/AAAA-MM-JJ/   copies avant chaque grosse modification
NOTES.md            journal des décisions
.github/workflows/pages.yml   publication GitHub Pages
```

- **Fabriquer** : `python3 src/build.py` (à lancer depuis la racine). Il écrit `site/index.html` et un dossier par page.
- **Après avoir ajouté un pays** dans `src/pays.py` : `python3 src/sprite.py` puis `python3 src/build.py`.
- **Bilingue FR/EN** : tous les textes sont écrits `{{texte FR||text EN}}`. Le build vérifie qu'il ne reste ni `{{` ni `[[` dans le résultat : en JS, écrire `[ [` (avec une espace) au lieu de `[[`, sinon le build échoue. Seul le choix de langue est mémorisé (localStorage).
- **Adresses propres** : chaque page a son adresse (munint.fr/bureau/, /contact/, /simulations/, /mun/, /mun-classique/, /mun-proces/, /mun-crise/, /guide-g20/, /guide-truman/, /prochaine/, /mentions-legales/). Le build crée `site/<page>/index.html` avec `<base href="../">` ; la racine a `<base href="./">` ; `site/404.html` a `<base href="/">`. Les liens internes sont `href="bureau/"`, l'accueil `href="./"`. Le routeur JS lit le chemin (`pageDeLUrl()`), et les anciens liens `#bureau` sont redirigés (replaceState).
- **Pages** (`<main class="page" id="p-...">`) : accueil, prochaine, mun (onglets classique / procès / crise, chacun avec sous-onglets tirés des study guides), simulations (galerie + palmarès), guide-g20 et guide-truman (lecteur de pages webp + PDF), bureau, contact, mentions-legales.
- **Suivi des clics** : chaque bouton a un `data-track` (obligatoire pour tout nouveau bouton). La fonction `track(n)` appelle GoatCounter s'il est installé (pas encore le cas).
- Polices locales dans `site/fonts/` : Anton 400, Inter 400 à 800.

### Annoncer une simulation
1. Dans `src/build.py`, remplir `PROCHAINE` (format, titre, date, heure, lieu, affiche, guide, description ; textes en `FR||EN`). L'onglet « Prochaine simulation » s'active.
2. Mettre l'affiche dans `site/img/`.
3. Après la séance : la déplacer dans `SIMULATIONS` (avec le palmarès : `("b"` Best Delegate ou `"m"` mention, prénom, nom, délégation `FR||EN`, code drapeau ou `None`)), puis remettre `PROCHAINE = None`.

### Nouveau bureau
Ajouter un dict en **tête** de `BUREAUX` dans `src/build.py` (id, nom, période, membres). Les boutons de choix de mandat (`bureau-mandat-<id>`) n'apparaissent qu'à partir de deux mandats.

---

## 3. Mise en ligne

- Hébergement : **GitHub Pages**, dépôt `tymorbougarras/mun-int`. Tout envoi sur `main` qui touche `site/` publie automatiquement (`.github/workflows/pages.yml`, `cancel-in-progress: false` pour ne pas couper une publication en cours).
- Domaine **munint.fr** acheté chez OVH le 6 décembre 2026 (renouvellement en décembre 2027, 7,79 € HT). `site/CNAME` = munint.fr. HTTPS activé.
- **Le dépôt doit rester public** : avec un compte GitHub gratuit, Pages ne marche que sur un dépôt public. (Le 7 décembre 2026, le dépôt a été passé en privé sur le conseil d'un ami, le site a disparu ; réparé en le repassant en public, en réactivant Pages avec la source « GitHub Actions » et le domaine munint.fr, puis en relançant le workflow.)
- Réglages GitHub faits le 7 décembre : règle de protection sur `main` (pas de force-push ni de suppression, l'admin peut passer outre ; pas de pull request obligatoire), wiki et projets désactivés, alertes Dependabot et signalement privé de vulnérabilités activés. Un collaborateur a été ajouté (Hideobrain).
- **Dossier temporaire `site/boomerang/`** (mis en ligne le 16 décembre 2026) : maquette du projet d'école Boomerang de Tymor, sans lien avec le club, en ligne sur munint.fr/boomerang/ juste pour un cours le 16 décembre. Page `noindex`, aucun lien depuis le site. À supprimer après le cours (`git rm -r site/boomerang` puis publier). `build.py` ne touche pas ce dossier.
- Si la publication échoue avec « Deployment failed, try again later » : c'est GitHub, relancer le workflow à la main (workflow_dispatch), pas « re-run ».
- Procédure utilisée pour publier depuis la branche de travail :
  ```
  git fetch origin main && git checkout -B main origin/main
  git merge --no-ff <branche> -m "Nouvelle version : ..." && git push origin main
  git checkout <branche> && git merge --ff-only main && git push
  ```
  puis suivre la publication : `gh api "repos/tymorbougarras/mun-int/actions/runs?branch=main&per_page=1"` jusqu'à `completed success`.

---

## 4. Règles de travail (demandées par Tymor)

- **Répondre en français**, simplement.
- **Sauvegarder avant toute grosse modification** dans `sauvegardes/AAAA-MM-JJ/` (dernier dossier : `2026-12-07b`).
- **Maquette d'abord** quand c'est demandé : on montre les changements sans toucher au vrai site, et on ne met en ligne que quand Tymor le demande. La maquette a été publiée comme artifact Claude (« Maquette MUN'int »).
- **Avant chaque mise en ligne** : lancer la vérification complète (`tests/verification-complete.js`) et ne publier que si elle est propre ; tester sur ordinateur **et** téléphone.
- Tout nouveau bouton a un `data-track`.
- Tenir `NOTES.md` (et ce fichier) à jour.
- Ne rien garder d'une visite à l'autre sauf la langue (pas de compteur ni d'état d'easter egg mémorisé).
- Respecter « moins d'animations » (`prefers-reduced-motion` : variable `calme` dans le JS).

---

## 5. Design : décisions prises

- **Direction artistique** des study guides : papier crème, bordeaux, violet ; fonds sombres de nuit. Couleur d'accent **champagne** `--lil: #e8d6ae` (plus de mauve clair).
- **Polices : Anton (grands titres) et Inter (tout le reste). Jamais Playfair** (Tymor ne l'aime pas). Une seule police par phrase.
- Pas de petits textes au-dessus des titres, pas de petites capitales espacées, pas de phrases de remplissage, pas de statistiques, pas de planning minuté ni de durée de séance, jamais de nombre de personnes par rôle.
- On écrit « study guide », même en français.
- Coins arrondis partout. Animations lentes.
- **Logo** : version autocollant propre de l'affiche Canva (`img/logo-club.webp`), partout (barre, pied de page, transition, onglet). Sur l'accueil : grand logo sans cadre, en relief, halo bordeaux/violet, reflet (13 s), flottement (15 s), inclinaison qui suit la souris. Sa taille suit celle du titre MUN'INT (`--T` et `--K` sur `.hero`) pour garder les proportions partout.
- **Accueil** en un seul écran : logo et titre en un bloc (logo à gauche), accroche en blanc et champagne, boutons en dessous ; pancartes (affiches de toutes les simulations, la plus récente devant) qui tournent toutes seules toutes les 6 s (pause au survol, 12 s après un clic, hors écran) ; clic sur une affiche de côté = elle passe devant, clic sur celle de devant = ouvre Simulations à son niveau ; bandeau de drapeaux encadrés. Idée du logo en pancarte au milieu des affiches : testée puis refusée.
- **Menu** : « Prochaine simulation » en dernier, séparé par un trait. Bouton WhatsApp en haut de chaque page. Boutons WhatsApp / Instagram doux (fond léger, cadre coloré).
- **Transition de page** : volet bordeaux depuis la gauche, violet depuis la droite, trait néon blanc et logo (1,1 s).
- **Transition de langue** : même mouvement, mais les volets forment le drapeau de la langue choisie en plein écran (Union Jack pour EN, tricolore pour FR, `img/transition-gb.svg` / `transition-fr.svg`, légèrement assombris), sans le logo. Le texte change pendant que l'écran est couvert.
- **Page MUN** : le concept, pas le club. Schéma de l'hémicycle, 3 grandes cartes de format, sommaire à gauche avec icônes, bouton « Suivant », déroulé en frise.
- **Contact** : cartes arrondies, encadré « Première fois ? » en 3 étapes.
- **Bureau** : portrait détouré dans une arche bordeaux-violet (la tête dépasse), plaque champagne qui chevauche le bas de l'arche (prénom, nom, losange, rôle) ; étiquette dorée « Co-fondateur/Co-fondatrice ». Ordre : Lou, Tymor (au centre), Mathieu en haut ; sur téléphone Tymor et Mathieu, puis Lou et Violette. Fond : carte du monde en points (`img/carte-points.svg`). Même filtre photo pour les 7 (originaux dans `sauvegardes/2026-12-07/bureau/`).
- **Palmarès** : médaille dorée (Best Delegate), violette (mention), pays calés à droite avec drapeau.
- **Pas de sélection de texte** sur le site (`user-select:none`, sauf champs de saisie), pas de rectangle bleu au toucher, pas de contour au clic souris (le contour reste au clavier).
- Pas de page Activités ni de page Study guides (on y accède par Simulations et la page MUN).

---

## 6. Easter eggs (tous en ligne)

Principe commun sur le bureau : chaque clic sur la photo la fait gigoter un peu plus ; au **15e clic rapide** (moins de 1,5 s entre deux clics) l'effet se déclenche. Rien n'est mémorisé. Chacun envoie `track("easter-<nom>")`.

- **Bandeau des pays (accueil)** : 130 pays actuels et historiques avec fun facts FR/EN (`src/pays.py`). Chaque clic fait sautiller le drapeau sur place avec des étincelles ; au 7e clic rapide, une fiche fun fact s'ouvre (avec son drapeau et un compteur de fun facts découverts, remis à zéro à chaque visite). Le statut (dates) n'est indiqué que pour les pays qui n'existent plus. Drapeaux : flag-icons (MIT) + drapeaux historiques dessinés (su, ddr, vns, yu, texas, rau, zanzibar, sealand, austria-hungary, prusse, hawaii, venise, grande-colombie). Le bandeau se fait glisser à la souris ou au doigt. L'envol du drapeau vers la fiche a été retiré à la demande du club.
- **Timothée** : des bonbons en papillote aux couleurs du club tombent de lui, s'éparpillent loin à gauche et à droite, s'écrasent au sol et disparaissent (clin d'œil à une simulation).
- **Lou** : écran assombri, éclairs, flashs, la page tremble, et sa photo devient sa version du trombinoscope (`img/bureau-lou-2.webp`). Elle redevient normale après 10 s ou quand on quitte le bureau.
- **Emrick** : une malette lui tombe dans la main, une trottinette aux couleurs du club arrive sous lui, il prend son élan et file hors de l'écran ; 10 s après il revient en freinant. Annulé seulement si on quitte le bureau ou si on fait vraiment défiler (plus de 80 px ; un tap sur téléphone bougeait la page d'un pixel et annulait tout).
- **Violette** : nuage de fumée avec étincelles dorées, elle apparaît en costard bordeaux (`img/bureau-violette-2.webp`, tirée de l'affiche « Bureau exécutif »), se lève hors de son cadre et lance 14 bonbons en cloche à Timothée, qui sursaute à chaque bonbon ; après 10 s elle se rassoit dans la fumée. Sur téléphone, Timothée est plus bas : les bonbons partent vers le bas.
- **Vincent** (page Simulations, ligne « Mention honorable » de la séance 01) : la ligne tremble avec des paillettes ; au 15e clic il devient une fée rose (corps, ailes, chapeau, baguette, tête = sa photo #OPENTOWORK `img/vincent-fee.webp`) qui virevolte à travers l'écran puis s'envole.
- Idées proposées mais pas faites : VETO, marteau de séance, etc.

### Pièges techniques connus
- Ne jamais poser de variable CSS animée sur `body` ou `html` (la barre de progression le faisait : toute la page se recalculait, d'où les lenteurs du bureau).
- Les effets qui dépassent de l'écran doivent être dans un calque `position:fixed` avec `overflow:hidden; contain:strict` (sinon la page s'élargit sur téléphone, cas de la fumée de Violette).
- WAAPI : les `offset` des keyframes doivent être croissants ; mettre l'easing par keyframe si on ne veut pas qu'il s'applique à toute l'animation.
- Pour un objet qui apparaît plus tard, le créer au moment voulu (setTimeout) plutôt qu'avec un `delay` + `fill:both` (sinon il reste figé à l'écran).
- Images : les chemins sont relatifs grâce à `<base>` ; sans lui, `/simulations/img/...` donne 404.

---

## 7. Tests (`tests/`)

Lancer d'abord un serveur local : `cd site && python3 -m http.server 8765`, puis depuis la racine du dépôt : `node tests/<script>.js` (Playwright avec Chromium).

- `verification-complete.js` : toutes les pages et tous les sous-onglets sur ordinateur, tablette, téléphone et petit téléphone (débordements, images cassées, liens morts, menu, visionneuse, zoom des affiches) ; écrit les captures dans `apercus/`. ~8 minutes. Doit finir par `ERREURS: []`.
- `egg-timothee.js`, `egg-lou.js`, `egg-emrick.js`, `egg-violette.js`, `egg-vincent.js` : chaque easter egg sur ordinateur et téléphone.
- `conditions.js` : easter eggs avec « moins d'animations », en anglais, sur tablette, petit téléphone.
- `panel.js` : parcours complet du MUN Panel (ordinateur, téléphone, petit téléphone, animations coupées).
- `adresses.js` (adresses propres et redirections), `affiches.js` (pancartes de l'accueil), `langue.js` (transition de langue), `drapeaux.js` (bandeau).
- Dans Playwright, cliquer sur les éléments animés avec `{force:true}`.
- Les captures des tests d'easter eggs vont dans `/tmp/munint-tests/`.

Ligne `wide: SPAN.glow` sur l'accueil dans la vérification complète : c'est le halo décoratif du logo, normal (pas de débordement).

---

## 8. Historique

- **13 nov. 2026** : création du dépôt, publication GitHub Pages du dossier `site/`.
- **5 déc.** : accueil sans événement à venir, Truman passé en simulation passée, `NOTES.md`.
- **6 déc.** : domaine munint.fr (OVH) et CNAME ; refonte sur la DA des study guides ; logo ; bureau, page MUN en profondeur, prochaine simulation, mentions légales ; palmarès ; transitions lentes.
- **7 déc.** (grosse journée) : onglets arrondis ; fond Art déco du bureau ; logo propre partout et grand logo en relief sur l'accueil ; page MUN (hémicycle, frise, sommaire) ; page contact ; palmarès avec médailles ; suppression de Playfair ; bureau en arches et plaques, carte du monde, filtre photo commun, mandat 2026 ; accueil (logo et titre en bloc, pancartes de toutes les simulations) ; easter egg du bandeau (107 puis 130 pays) ; correctif de performance ; fonds de toutes les pages ; transition de langue.
  - Incident : dépôt passé en privé, site hors ligne, réparé (voir §3).
  - Mise en ligne : adresses propres, transitions de langue au drapeau, logo plus grand, drapeaux qui sautillent.
  - Maquette puis mise en ligne finale : easter eggs Timothée, Lou, Emrick (trottinette), Violette, Vincent ; affiches de l'accueil plus fluides ; plus de sélection de texte. Vérification complète propre avant la publication (commit `2be8bb8` sur `main`).

---

## 9. Reste à faire

- Noms de famille des Best Delegate et mentions honorables (champ nom vide dans `SIMULATIONS` ; Tymor les donnera).
- GoatCounter : créer le compte, ajouter le script ; puis mettre à jour les mentions légales (elles disent « aucun outil de mesure d'audience »).
- Référencement : sitemap, robots.txt, image de partage 1200×630, schema.org, Google Search Console.
- La maquette artifact n'a pas les derniers changements (trottinette, non-sélection du texte).
- Possible : faire défiler doucement jusqu'à Timothée sur téléphone pendant l'easter egg de Violette.

## 9 bis. MUN Panel (munint.fr/panel/)

Outil de séance (chrono, appel, orateurs, motions, votes, récap), mis en ligne le 15 décembre 2026. C'est une page à part : un deuxième document à la fin de `src/template.html`, après la ligne `<!-- ===== MUN PANEL … -->`, que `src/build.py` écrit dans `site/panel/index.html`. Une page par adresse (`/panel/`, `/panel/g20/`, `/panel/neutre/g20/`…). Délégations dans `src/panel_pays.py`, presets fabriqués à partir de `SIMULATIONS` + `PANEL` (adresse, délégations, pays cités dans le study guide) dans `src/build.py`. Base champagne, interface allégée (le reste dans le menu), historique de séance, points d'ordre dans la bande, « Tout réinitialiser ». Détails dans `NOTES.md` (section MUN Panel). Test : `node tests/panel.js`.

## 10. Autres outils liés au club

- Un skill « mun-int-fiches » fabrique les PDF de fiches rôles / pays (une page A4 par délégation, mise en page Art déco avec logo) pour les séances.
