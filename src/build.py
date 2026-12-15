import os, re, json, shutil
from pays import PAYS, STATUT
import panel_pays as PP

ICI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ICI, "..", "site")

# ============================ DONNÉES (à modifier ici) ============================

# Contacts, dans l'ordre d'importance. Lien vide "" = bouton masqué.
LIENS = {
    "whatsapp": "https://chat.whatsapp.com/INtJv0gZZjO2z2oIX1DgmT",
    "instagram": "https://www.instagram.com/modelun_int/",
}
MAIL = "modelunitednationsint@gmail.com"

# Simulations, de la plus récente à la plus ancienne.
SIMULATIONS = [
    # (n°, format, titre, date, horaire, lieu, affiche, guide, description,
    #  palmarès : liste de (type, prénom, nom, délégation ou rôle FR||EN, drapeau)
    #   type "b" = Best Delegate, "m" = mention honorable ; nom "" tant qu'il n'est pas connu ;
    #   drapeau = code d'un fichier de site/img/drapeaux/, ou None (procès))
    ("04", "Classique · G20||Classic · G20", "La crise financière de 2008||The 2008 financial crisis",
     "Jeu. 3 déc. 2026||Thu. 3 Dec 2026", "18h – 20h", "Amphi 10", "affiche_g20.jpg", "g20",
     "Washington, 14 novembre 2008. Les vingt délégations du G20 doivent s'accorder sur une déclaration commune pour sauver l'économie mondiale et éviter une nouvelle crise.||Washington, 14 November 2008. The twenty G20 delegations must agree on a joint declaration to rescue the world economy and prevent another crisis.",
     [("b", "Zeinab", "", "Japon||Japan", "jp"), ("m", "Timothé", "", "États-Unis||United States", "us")]),
    ("03", "Procès historique||Historical trial", "Le procès de Harry Truman||The trial of Harry Truman",
     "Jeu. 19 nov. 2026||Thu. 19 Nov 2026", "17h30 – 19h", "Amphi 10", "affiche_truman.jpg", "truman",
     "Hiroshima et Nagasaki, 1945. Un procès fictif rejuge la décision de Harry Truman de larguer deux bombes atomiques sur le Japon : accusation, défense, témoins et verdict.||Hiroshima and Nagasaki, 1945. A mock trial re-examines Harry Truman's decision to drop two atomic bombs on Japan: prosecution, defence, witnesses and verdict.",
     [("b", "Ruben", "", "Accusé||Defendant", None), ("m", "Emrick", "", "Procureur||Prosecutor", None),
      ("m", "Guillermo", "", "Procureur||Prosecutor", None)]),
    ("02", "Classique · ONU||Classic · UN", "La crise des missiles de Cuba||The Cuban Missile Crisis",
     "Mer. 14 oct. 2026||Wed. 14 Oct 2026", "17h – 19h", "Amphi 11", "affiche_cuba.png", "",
     "Octobre 1962. Des missiles soviétiques sont découverts à Cuba et le monde frôle la guerre nucléaire. Les délégations doivent trouver une issue avant l'escalade.||October 1962. Soviet missiles are found in Cuba and the world edges towards nuclear war. Delegations must find a way out before it escalates.",
     [("b", "Ruben", "", "États-Unis||United States", "us"), ("m", "Alexandre", "", "Corée du Nord||North Korea", "kp"),
      ("m", "Inio", "", "Yougoslavie||Yugoslavia", "yu")]),
    ("01", "Débat||Debate", "Le trafic d'armes illégales||Illegal arms trafficking",
     "Mer. 25 mars 2026||Wed. 25 March 2026", "19h30 – 22h", "J006", "affiche_armes.png", "",
     "La séance découverte du club : un premier débat sur le trafic d'armes illégales pour apprendre les règles d'un MUN.||The club's introductory session: a first debate on illegal arms trafficking to learn the rules of a MUN.",
     [("b", "Alexandre", "", "Corée du Nord||North Korea", "kp"), ("m", "Vincent", "", "France||France", "fr")]),
]

# Prochaine simulation : None tant qu'aucune n'est programmée. Sinon, par exemple :
# PROCHAINE = {"format": "Classique · ONU||Classic · UN", "titre": "Titre FR||Title EN",
#              "date": "Jeu. 15 janv. 2027||Thu. 15 Jan 2027", "heure": "18h – 20h", "lieu": "Amphi 10",
#              "affiche": "affiche_xxx.jpg", "guide": "", "description": "Texte FR||Text EN"}
PROCHAINE = None

# Study guides : images dans site/guides/<id>/NN.webp (zoom) et NN-s.webp (liste), PDF dans site/docs/
GUIDES = [
    {"id": "g20", "pages": 31, "pdf": "docs/guide-g20-crise-2008.pdf", "taille": "18 Mo",
     "titre": "La crise financière de 2008||The 2008 financial crisis"},
    {"id": "truman", "pages": 47, "pdf": "docs/guide-proces-truman.pdf", "taille": "11 Mo",
     "titre": "Le procès de Harry Truman||The trial of Harry Truman"},
]

BUREAU = [  # (rôle FR, rôle EN, prénom, nom, photo, mention) — d'après le trombinoscope
    # Ordinateur : Lou, Tymor (au milieu), Mathieu en haut, puis les autres. Téléphone : Tymor, Mathieu, puis Lou, Violette...
    ("Président", "President", "Tymor", "Bougarras", "tymor", "Co-fondateur||Co-founder"),
    ("Vice-président", "Vice-President", "Mathieu", "Viala", "mathieu", ""),
    ("Vice-présidente", "Vice-President", "Lou", "Dixneuf", "lou", "Co-fondatrice||Co-founder"),
    ("Trésorière", "Treasurer", "Violette", "Milian", "violette", ""),
    ("Secrétaire générale", "Secretary General", "Timothée", "Truong", "timothee", ""),
    ("Responsable communication", "Head of Communications", "Emrick", "Rakotomahefason", "emrick", ""),
    ("Responsable événementiel", "Head of Events", "Marwa", "Ouaboun", "marwa", ""),
]

# Mandats du bureau, du plus récent au plus ancien : la page s'ouvre sur le premier.
# Pour le bureau suivant (année scolaire), ajouter un dict EN TÊTE de liste avec sa propre liste de membres.
# Le sélecteur de mandats n'apparaît que lorsqu'il y en a plus d'un.
BUREAUX = [
    {"id": "2026", "nom": "Bureau 2026||2026 board", "periode": "Janvier – décembre 2026||January – December 2026",
     "membres": BUREAU},
]

# MUN Panel (munint.fr/panel/) : un preset par simulation, fabriqué à partir de SIMULATIONS et PROCHAINE.
# Le type de séance vient du format (« Procès… » = procès, « Crise… » = crise, sinon classique).
# Pour chaque simulation (n°, ou "prochaine") : l'adresse du preset (munint.fr/panel/<adresse>/), les délégations,
# et les autres pays ou organisations cités dans le study guide (ajoutés si on coche l'option, ou depuis « Délégations »).
# Les noms sont écrits en français, comme dans src/panel_pays.py. Sans délégations, le preset s'ouvre sur leur choix.
PANEL = {
    "04": {"adresse": "g20",
           "delegations": ["États-Unis", "Canada", "Mexique", "Brésil", "Argentine", "Royaume-Uni", "France", "Allemagne", "Italie",
                           "Union européenne", "Russie", "Turquie", "Arabie saoudite", "Afrique du Sud", "Inde", "Chine", "Japon",
                           "Corée du Sud", "Indonésie", "Australie"],  # les 20 délégations votantes du study guide G20
           "cites": ["Espagne", "Pays-Bas", "FMI", "Banque mondiale", "ONU", "Forum de stabilité financière"]},  # observateurs et invités (guide, p. 11)
    "03": {"adresse": "truman",
           "delegations": ["Juges", "Procureurs", "Avocats", "Victimes", "Accusé", "Témoin"],  # les rôles du study guide Truman
           "cites": ["États-Unis", "Japon", "URSS", "Allemagne"]},  # les pays dont parle le study guide
    "02": {"adresse": "cuba", "delegations": [], "cites": []},
    "01": {"adresse": "armes", "delegations": [], "cites": []},
}

# Bandeau défilant de l'accueil et fun facts de l'easter egg : voir src/pays.py (puis python3 src/sprite.py)

# =================================================================================

ICON = {
    "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6a9.4 9.4 0 0 0-8.1 14.1L2.6 21.4l4.8-1.3A9.4 9.4 0 1 0 12 2.6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M8.6 7.6c.3-.5.6-.5.9-.5h.6c.2 0 .4.1.5.4l.8 1.9c.1.2 0 .4-.1.6l-.6.7c-.1.2-.2.3 0 .6.6 1 1.6 2 2.7 2.6.3.2.4.1.6 0l.7-.8c.2-.2.4-.2.6-.1l1.8.9c.2.1.4.2.4.4 0 .5-.2 1.3-.9 1.7-.6.4-1.6.5-3.3-.2-2-.8-3.6-2.6-4.3-3.8-.6-1.1-.8-2.3-.4-3.2z" fill="currentColor"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.4" cy="6.6" r="1.3" fill="currentColor"/></svg>',
    "ml": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
}
STR = '<svg class="str" viewBox="0 0 200 36" preserveAspectRatio="none" aria-hidden="true"><path d="M4 36 L100 5 L196 36"/><circle cx="100" cy="5" r="4"/></svg>'


def frame(img, alt, lazy=True):
    lz = ' loading="lazy"' if lazy else ""
    return f'<div class="hang">{STR}<div class="fr-frame"><div><img src="img/{img}" alt="{alt}"{lz}></div></div></div>'


def contact3(src):
    """Les 3 contacts, toujours dans le même ordre : WhatsApp, Instagram, e-mail."""
    return (f'<a class="btn wa lg" data-lien="whatsapp" data-track="{src}-whatsapp">{ICON["wa"]}{{{{Rejoindre la communauté WhatsApp||Join the WhatsApp community}}}}</a>'
            f'<a class="btn ig lg" data-lien="instagram" data-track="{src}-instagram">{ICON["ig"]}{{{{Suivre sur Instagram||Follow on Instagram}}}}</a>'
            f'<a class="btn ml lg" href="mailto:{MAIL}" data-track="{src}-mail">{ICON["ml"]}{{{{Écrire un e-mail||Send an e-mail}}}}</a>')


def chans():
    """Les 3 contacts, dans l'ordre : WhatsApp, Instagram, e-mail."""
    ligne = '<a class="chan {c}" {lien} data-track="contact-{k}"><span class="ic">{ico}</span><div><h3>{nom}</h3><p>{sous}</p></div><span class="go"><b>{act}</b><i>{fl}</i></span></a>'
    return (ligne.format(c="c1", lien='data-lien="whatsapp"', k="whatsapp", ico=ICON["wa"], nom="WhatsApp",
                         sous="{{La communauté du club||The club community}}", act="{{Rejoindre||Join}}", fl="→")
            + ligne.format(c="c2", lien='data-lien="instagram"', k="instagram", ico=ICON["ig"], nom="Instagram",
                           sous="@modelun_int", act="{{Suivre||Follow}}", fl="↗")
            + ligne.format(c="c3", lien=f'href="mailto:{MAIL}"', k="mail", ico=ICON["ml"], nom="E-mail",
                           sous=MAIL.replace("@", "@<wbr>"), act="{{Écrire||Write}}", fl="→"))


def prochaine():
    p = PROCHAINE
    if not p:
        return ('<div class="nx nx-empty"><div class="hang">' + STR + '<div class="fr-frame"><div></div></div></div>'
                '<div><h2>{{Aucune simulation n\'est programmée pour le moment.||No simulation is scheduled yet.}}</h2>'
                '<p>{{La prochaine sera annoncée ici et sur WhatsApp.||The next one will be announced here and on WhatsApp.}}</p>'
                f'<a class="btn wa lg" data-lien="whatsapp" data-track="prochaine-whatsapp">{ICON["wa"]}{{{{Rejoindre le WhatsApp||Join the WhatsApp}}}}</a></div></div>')
    g = (f'<a class="btn ghost lg" href="#guide-{p["guide"]}" data-track="prochaine-guide">{{{{Lire le study guide||Read the study guide}}}}</a>' if p.get("guide") else "")
    return (f'<div class="nx">{frame(p["affiche"], "Affiche : " + p["titre"].split("||")[0], lazy=False)}'
            f'<div><span class="fmt">{{{{{p["format"]}}}}}</span><h2 class="ti">{{{{{p["titre"]}}}}}</h2>'
            f'<div class="info"><div><span>Date</span><b>{{{{{p["date"]}}}}}</b></div><div><span>{{{{Horaire||Time}}}}</span><b>{p["heure"]}</b></div><div><span>{{{{Salle||Room}}}}</span><b>{p["lieu"]}</b></div></div>'
            f'<p class="d">{{{{{p["description"]}}}}}</p>'
            f'<div class="ctas"><a class="btn wa lg" data-lien="whatsapp" data-track="prochaine-inscription">{ICON["wa"]}{{{{S\'inscrire sur WhatsApp||Sign up on WhatsApp}}}}</a>{g}</div></div></div>')


MEDAILLE = ('<svg viewBox="0 0 24 24"><path d="M6.5 1.5h4.2l2.3 7H8.8z" fill="#7a0a0a"/><path d="M17.5 1.5h-4.2l-2.3 7h4.2z" fill="#4a185c"/>'
            '<circle cx="12" cy="15" r="7.2" fill="#d9b46a" stroke="#a37a34" stroke-width="1.2"/><circle cx="12" cy="15" r="5.2" fill="none" stroke="#fff3d6" stroke-width=".8" opacity=".7"/>'
            '<path d="M12 11.3l1.15 2.35 2.6.38-1.88 1.83.44 2.59L12 17.23l-2.31 1.22.44-2.59-1.88-1.83 2.6-.38z" fill="#fff8e6"/></svg>')
MENTION = ('<svg viewBox="0 0 24 24"><path d="M6.5 1.5h4.2l2.3 7H8.8z" fill="#4a185c" opacity=".35"/><path d="M17.5 1.5h-4.2l-2.3 7h4.2z" fill="#4a185c" opacity=".55"/>'
           '<circle cx="12" cy="15" r="7.2" fill="#f3ecf6" stroke="#4a185c" stroke-width="1.4"/>'
           '<path d="M12 11.3l1.15 2.35 2.6.38-1.88 1.83.44 2.59L12 17.23l-2.31 1.22.44-2.59-1.88-1.83 2.6-.38z" fill="#4a185c"/></svg>')


def gallery():
    out = ""
    for n, fmt, titre, date, heure, lieu, img, guide, desc, prix in SIMULATIONS:
        infos = "".join(f'<span>{x}</span>' for x in (f"{{{{{date}}}}}", heure, lieu) if x)
        g = (f'<a class="btn ink sm" href="#guide-{guide}" data-track="galerie-guide-{guide}">{{{{Lire le study guide||Read the study guide}}}} →</a>' if guide else "")
        alt = titre.split("||")[0]
        rows = ""
        for typ, pre, nom, deleg, dr in prix:
            lab = "Best Delegate" if typ == "b" else "{{Mention honorable||Honourable mention}}"
            sym = MEDAILLE if typ == "b" else MENTION
            fl = (f'<span class="fl"><img src="img/drapeaux/{dr}.svg" alt="" width="30" height="22" loading="lazy"></span>' if dr else "")
            rows += (f'<li class="aw {typ}" data-who="{pre.lower()}"><span class="sy" aria-hidden="true">{sym}</span>'
                     f'<span class="who"><b>{pre}{(" " + nom) if nom else ""}</b><em>{lab}</em></span>'
                     f'<span class="dl"><span>{{{{{deleg}}}}}</span>{fl}</span></li>')
        aw = f'<ul class="awards">{rows}</ul>' if rows else ""
        gd = f'<div class="sim-go">{g}</div>' if g else ""
        out += (f'<article class="sim" id="sim-{n}"><div class="sim-p">{frame(img, "Affiche : " + alt)}</div>'
                f'<div class="sim-card"><div class="meta"><span class="no">N° {n}</span><span class="fmt">{{{{{fmt}}}}}</span></div>'
                f'<h3>{{{{{titre}}}}}</h3><p class="w">{infos}</p>'
                f'<p class="d">{{{{{desc}}}}}</p>{aw}{gd}</div></article>\n')
    return out


def fan():
    # toutes les affiches ; la plus récente au premier plan, les boutons font tourner les pancartes
    # positions : 0 devant, 1 à droite, 2 à gauche, 3 derrière (au-delà de 4 affiches, les plus anciennes attendent derrière)
    out = ""
    for i, s in enumerate(SIMULATIONS):
        p = ["0", "1", "2", "3"][i] if i < 4 else "3"
        out += (f'<a href="#simulations" data-sim="sim-{s[0]}" data-pos="{p}" data-track="accueil-affiche-{s[0]}">'
                f'{frame(s[6], "Affiche : " + s[2].split("||")[0], lazy=i > 2)}</a>')
    return out


def readers():
    out = ""
    for g in GUIDES:
        i, n = g["id"], g["pages"]
        figs = "".join(f'<figure class="rd-p" data-i="{k}"><img src="guides/{i}/{k:02d}-s.webp" data-hd="guides/{i}/{k:02d}.webp" width="1000" height="563" alt="Page {k}"{" loading=\"lazy\"" if k > 2 else ""}><figcaption>{k}</figcaption></figure>' for k in range(1, n + 1))
        out += f'''<main class="page reader" id="p-guide-{i}">
<div class="rd-bar"><div class="wrap">
  <a class="btn ghost sm" href="#simulations" data-track="lecteur-retour">←<span class="lbl"> Simulations</span></a>
  <div class="rd-t"><b>{{{{{g["titre"]}}}}}</b><span><span class="lbl">Page </span><span class="cur">1</span> / {n}</span></div>
  <div class="rd-z" role="group" aria-label="Zoom"><button type="button" aria-label="Plus petit">−</button><button type="button" aria-label="Plus grand">+</button></div>
  <button class="btn ink sm rd-full" type="button" data-track="lecteur-plein-ecran-{i}">{{{{Plein écran||Full screen}}}}</button>
  <a class="btn ghost sm dl" href="{g["pdf"]}" download data-track="lecteur-pdf-{i}">PDF <span class="lbl">· {g["taille"]}</span></a>
</div></div>
<div class="rd-scroll"><div class="wrap"><p class="rd-tip">{{{{Touchez une page pour l'ouvrir en grand et zoomer.||Tap a page to open it full size and zoom.}}}}</p></div><div class="rd-list">{figs}</div></div>
</main>
'''
    return out


SPRITE_COLS = 16  # doit correspondre à src/sprite.py


def _sprite_codes():
    return list(dict.fromkeys(c for c, *_ in PAYS))


def marq():
    codes = _sprite_codes()
    out = ""
    for i, (c, nom, *_r) in enumerate(PAYS):
        k = codes.index(c)
        out += (f'<span class="pz" data-i="{i}"><i class="fl" style="--x:{k % SPRITE_COLS};--y:{k // SPRITE_COLS}"></i>'
                f'{{{{{nom}}}}}</span>')
    return out


def pays_json():
    def deux(s):
        fr, _, en = s.partition("||")
        return [fr, en or fr]
    def statut(nom):
        k, per, txt = STATUT.get(nom.split("||")[0], ("v", "", "Existe toujours||Still exists"))
        return {"k": k, "p": deux(per) if per else ["", ""], "s": deux(txt)}
    data = [{"c": c, "n": deux(n), "d": deux(d), "t": deux(t), "x": deux(x), **statut(n)} for c, n, d, t, x in PAYS]
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def team():
    def carte(m):
        fr, en, pre, nom, ph, co = m
        c = f'<span class="co">{{{{{co}}}}}</span>' if co else ""
        return (f'<article class="mb" data-ph="{ph}"><div class="mb-st"><img src="img/bureau-{ph}.webp" width="640" height="800" alt="{pre} {nom}" loading="lazy"></div>'
                f'<div class="mb-pl">{c}<p class="nm"><b>{pre}</b> <span>{nom}</span></p><i class="mb-or" aria-hidden="true"></i><h4 class="role">{{{{{fr}||{en}}}}}</h4></div></article>\n')
    sel = ""
    if len(BUREAUX) > 1:
        sel = '<nav class="mandats" aria-label="Mandats">' + "".join(
            f'<button type="button" class="mdt{" on" if i == 0 else ""}" data-m="{b["id"]}" data-track="bureau-mandat-{b["id"]}">{{{{{b["nom"]}}}}}</button>'
            for i, b in enumerate(BUREAUX)) + "</nav>"
    blocs = ""
    for i, b in enumerate(BUREAUX):
        blocs += (f'<div class="mandat" data-m="{b["id"]}"{"" if i == 0 else " hidden"}>'
                  f'<div class="periode"><p><svg viewBox="0 0 24 24"><use href="#i-cal"/></svg><b>{{{{{b["nom"]}}}}}</b><i aria-hidden="true"></i><span>{{{{{b["periode"]}}}}}</span></p></div>'
                  f'<div class="team">' + "".join(carte(m) for m in b["membres"]) + '<i class="brk"></i></div></div>')
    return sel + blocs


def panel_data():
    """Catalogue des délégations et presets du MUN Panel."""
    def deux(s):
        fr, _, en = s.replace("'", "’").partition("||")
        return [fr, en or fr]
    cats = [("pays", "Pays||Countries", PP.ACTUELS), ("autres", "Observateurs et territoires||Observers and territories", PP.AUTRES),
            ("hist", "Pays historiques||Historical countries", PP.HISTORIQUES), ("org", "Organisations||Organisations", PP.ORGANISATIONS),
            ("lobby", "ONG et lobbys||NGOs and lobbies", PP.LOBBYS), ("roles", "Rôles de procès||Trial roles", PP.ROLES)]
    out, index = [], {}
    for ci, (k, nom, liste) in enumerate(cats):
        items = []
        for ii, (f, n) in enumerate(liste):
            if k == "roles":
                f = None
            elif isinstance(f, str):
                assert os.path.exists(os.path.join(SITE, "img", "drapeaux", f + ".svg")), "drapeau manquant : " + f
            items.append({"f": list(f) if isinstance(f, tuple) else f, "n": deux(n)})
            index.setdefault(n.split("||")[0], [ci, ii])
        out.append({"k": k, "n": deux(nom), "items": items})
    def typ(fmt):
        f = fmt.split("||")[0].lower()
        return "proces" if f.startswith("procès") else "crise" if f.startswith("crise") else "classique"
    def liste(cle, champ):
        noms = PANEL.get(cle, {}).get(champ, [])
        for n in noms:
            assert n in index, f"MUN Panel : « {n} » n'est pas dans src/panel_pays.py"
        return [index[n] for n in noms]
    def adresse(cle, defaut):
        a = PANEL.get(cle, {}).get("adresse") or defaut
        assert re.fullmatch(r"[a-z0-9-]+", a) and a != "neutre", f"MUN Panel : adresse « {a} » (minuscules, chiffres et tirets)"
        return a
    presets = []
    if PROCHAINE:
        presets.append({"id": "prochaine", "slug": adresse("prochaine", "prochaine"), "no": "", "titre": deux(PROCHAINE["titre"]), "type": typ(PROCHAINE["format"]),
                        "guide": PROCHAINE.get("guide", ""), "dels": liste("prochaine", "delegations"), "cites": liste("prochaine", "cites")})
    for s in SIMULATIONS:
        presets.append({"id": s[0], "slug": adresse(s[0], s[0]), "no": s[0], "titre": deux(s[2]), "type": typ(s[1]), "guide": s[7],
                        "dels": liste(s[0], "delegations"), "cites": liste(s[0], "cites")})
    slugs = [p["slug"] for p in presets]
    assert len(set(slugs)) == len(slugs), "MUN Panel : deux presets ont la même adresse"
    return json.dumps({"cats": out, "presets": presets}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def bilingue(t):
    """{{FR||EN}} -> deux <span>, et apostrophes typographiques dans le texte visible."""
    t = re.sub(r"\{\{(.*?)\|\|(.*?)\}\}", lambda m: f'<span class="fr">{m.group(1)}</span><span class="en">{m.group(2)}</span>', t, flags=re.S)
    head, rest = t.split("<body", 1)
    body, script = rest.split("<script>", 1)
    body = re.sub(r">([^<]*)<", lambda m: ">" + m.group(1).replace("'", "’") + "<", body)
    return head + "<body" + body + "<script>" + script


# Le modèle contient deux documents : le site, puis le MUN Panel (page à part, plus légère).
t, panel = open(os.path.join(ICI, "template.html")).read().split("<!-- ======================= MUN PANEL", 1)
panel = panel.split("-->", 1)[1].lstrip()
t = (t.replace("[[ICON_WA]]", ICON["wa"])
      .replace("[[MARQ]]", marq())
      .replace("[[PAYS_JSON]]", pays_json())
      .replace("[[FAN]]", fan())
      .replace("[[GALLERY]]", gallery())
      .replace("[[READERS]]", readers())
      .replace("[[TEAM]]", team())
      .replace("[[CHANS]]", chans())
      .replace("[[MAIL]]", MAIL)
      .replace("[[PROCHAINE]]", prochaine())
      .replace("[[NEXT_CLS]]", "" if PROCHAINE else "vide"))
t = t.replace("[[CONTACT3]]", contact3("menu"))

for cle, url in LIENS.items():
    if url:
        t = t.replace(f'data-lien="{cle}"', f'href="{url}" target="_blank" rel="noopener"')
    else:
        t = re.sub(rf'<a [^>]*data-lien="{cle}"[^>]*>.*?</a>', "", t, flags=re.S)

t = bilingue(t)

assert "{{" not in t and "[[" not in t and "data-lien" not in t, "un marqueur n'a pas été remplacé"
# Liens propres : munint.fr/bureau/ au lieu de munint.fr/#bureau.
# Chaque page a son dossier (site/bureau/index.html…) avec une copie de la page et <base href="../">,
# pour que GitHub Pages réponde directement à l'adresse ; le routeur JS lit ensuite le chemin.
PAGES = re.findall(r'<main class="page[^"]*" id="p-([a-z0-9-]+)"', t)
ALIAS = re.findall(r'"(mun-[a-z]+)":\["mun"', t)
ROUTES = [x for x in PAGES + ALIAS if x != "accueil"]
t = t.replace('href="#accueil"', 'href="./"')
t = re.sub(r'href="#(' + "|".join(map(re.escape, ROUTES)) + r')"', r'href="\1/"', t)
# la racine fige aussi sa base, sinon après un changement d'adresse les images seraient cherchées dans /bureau/img/…
open(os.path.join(SITE, "index.html"), "w").write(t.replace("<head>", '<head>\n<base href="./">', 1))
for r in ROUTES:
    os.makedirs(os.path.join(SITE, r), exist_ok=True)
    open(os.path.join(SITE, r, "index.html"), "w").write(t.replace("<head>", '<head>\n<base href="../">', 1))
open(os.path.join(SITE, "404.html"), "w").write(t.replace("<head>", '<head>\n<base href="/">', 1))
# MUN Panel : site/panel/index.html. Les données sont injectées après les contrôles (le JSON contient des « [[ »).
panel = bilingue(panel)
assert "{{" not in panel and "[[P_DATA]]" in panel, "MUN Panel : un marqueur n'a pas été remplacé"
# Une page par adresse : /panel/, /panel/<preset>/, /panel/neutre/ et /panel/neutre/<preset>/ (le JS lit l'adresse).
data = panel_data()
panel = panel.replace("[[P_DATA]]", data)
shutil.rmtree(os.path.join(SITE, "panel"), ignore_errors=True)
for chemin in [""] + ["neutre"] + [s for p in json.loads(data)["presets"] for s in (p["slug"], "neutre/" + p["slug"])]:
    dossier = os.path.join(SITE, "panel", chemin)
    os.makedirs(dossier, exist_ok=True)
    base = "../" * (2 + chemin.count("/")) if chemin else "../"
    open(os.path.join(dossier, "index.html"), "w").write(panel.replace("<head>", f'<head>\n<base href="{base}">', 1))
print("MUN Panel :", len(panel), "octets")
print(len(t), "octets,", len(ROUTES), "pages avec leur propre adresse")
