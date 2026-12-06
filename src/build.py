import os, re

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
# (n°, format FR||EN, titre FR||EN, date FR||EN, horaire, lieu, affiche, guide)
SIMULATIONS = [
    ("04", "Crise · G20||Crisis · G20", "La crise financière de 2008||The 2008 financial crisis",
     "Jeu. 3 déc. 2026||Thu. 3 Dec 2026", "18h – 20h", "Amphi 10", "affiche_g20.jpg", "g20"),
    ("03", "Procès historique||Historical trial", "Le procès de Harry Truman||The trial of Harry Truman",
     "Jeu. 19 nov. 2026||Thu. 19 Nov 2026", "17h30 – 19h", "Amphi 10", "affiche_truman.jpg", "truman"),
    ("02", "Crise · ONU||Crisis · UN", "La crise des missiles de Cuba||The Cuban Missile Crisis",
     "Mer. 14 oct. 2026||Wed. 14 Oct 2026", "17h – 19h", "Amphi 11", "affiche_cuba.png", ""),
    ("01", "Débat||Debate", "Le trafic d'armes illégales||Illegal arms trafficking",
     "Mer. 25 mars 2026||Wed. 25 March 2026", "19h30 – 22h", "", "affiche_armes.png", ""),
]

# Guides d'étude : images dans site/guides/<id>/NN.webp (zoom) et NN-s.webp (liste), PDF dans site/docs/
GUIDES = [
    {"id": "g20", "pages": 31, "pdf": "docs/guide-g20-crise-2008.pdf", "taille": "18 Mo",
     "titre": "La crise financière de 2008||The 2008 financial crisis",
     "sous": "Sommet du G20, Washington, 14 et 15 novembre 2008.||G20 summit, Washington, 14–15 November 2008.",
     "seance": "Simulation n° 04 · 3 déc. 2026||Simulation no. 04 · 3 Dec 2026"},
    {"id": "truman", "pages": 47, "pdf": "docs/guide-proces-truman.pdf", "taille": "11 Mo",
     "titre": "Le procès de Harry Truman||The trial of Harry Truman",
     "sous": "Hiroshima et Nagasaki, 1945 : un président devant ses juges.||Hiroshima and Nagasaki, 1945: a president before his judges.",
     "seance": "Simulation n° 03 · 19 nov. 2026||Simulation no. 03 · 19 Nov 2026"},
]

# Bureau : (rôle FR, rôle EN, nom, mention "FR||EN" ou "")
BUREAU = [
    ("Président", "President", "Tymor Bougarras", "Co-fondateur||Co-founder"),
    ("Vice-présidente", "Vice-President", "Lou Dixneuf", "Co-fondatrice||Co-founder"),
    ("Vice-président", "Vice-President", "Mathieu Viala", ""),
    ("Secrétaire générale", "Secretary General", "Timothée Truong", ""),
    ("Trésorière", "Treasurer", "Violette Milian", ""),
    ("Responsable communication", "Head of Communications", "Emrick Rakotomahefason", ""),
    ("Événementiel et logistique", "Events and Logistics", "Marwa Ouaboun", ""),
]
PHOTOS = {"Lou Dixneuf": "lou", "Mathieu Viala": "mathieu", "Timothée Truong": "timothee",
          "Violette Milian": "violette", "Marwa Ouaboun": "marwa"}

# Bandeau défilant de l'accueil (délégations de nos simulations)
DELEGATIONS = ["États-Unis", "URSS", "Cuba", "Royaume-Uni", "France", "Chine", "Japon", "Allemagne",
               "Brésil", "Inde", "Union européenne", "Ghana", "Égypte", "Irlande", "Russie", "Arabie saoudite"]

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
    return (f'<div class="chan c1"><span class="o">{{{{1 · Le plus rapide||1 · Fastest}}}}</span><h3>WhatsApp</h3><p>{{{{La communauté du club : dates, salles, inscriptions.||The club community: dates, rooms, sign-ups.}}}}</p>'
            f'<a class="btn lg" data-lien="whatsapp" data-track="contact-whatsapp">{ICON["wa"]}{{{{Rejoindre||Join}}}} <span class="ar">→</span></a></div>'
            f'<div class="chan c2"><span class="o">{{{{2 · Les annonces||2 · Announcements}}}}</span><h3>Instagram</h3><p>@modelun_int</p>'
            f'<a class="btn lg" data-lien="instagram" data-track="contact-instagram">{ICON["ig"]}{{{{Suivre||Follow}}}} <span class="ar">↗</span></a></div>'
            f'<div class="chan c3"><span class="o">{{{{3 · Écoles et partenaires||3 · Schools and partners}}}}</span><h3>E-mail</h3><p>{MAIL}</p>'
            f'<a class="btn lg" href="mailto:{MAIL}" data-track="contact-mail">{ICON["ml"]}{{{{Écrire||Write}}}} <span class="ar">→</span></a></div>')


def gallery():
    out = ""
    for n, fmt, titre, date, heure, lieu, img, guide in SIMULATIONS:
        w = " <i>·</i> ".join(x for x in (f"{{{{{date}}}}}", heure, lieu) if x)
        g = (f'<a class="btn ink sm" href="#guide-{guide}" data-track="galerie-guide-{guide}">{{{{Lire le guide||Read the guide}}}} <span class="ar">→</span></a>' if guide else "")
        alt = titre.split("||")[0]
        out += (f'<article class="gi">{frame(img, "Affiche : " + alt)}'
                f'<span class="eb">N° {n} · {{{{{fmt}}}}}</span><h3>{{{{{titre}}}}}</h3><p class="w">{w}</p>{g}</article>\n')
    return out


def fan():
    # les 3 dernières affiches, la plus récente au centre
    a, b, c = SIMULATIONS[0], SIMULATIONS[1], SIMULATIONS[2]
    return "".join(f'<a href="#simulations" data-track="accueil-affiche">{frame(s[6], "Affiche : " + s[2].split("||")[0], lazy=False)}</a>' for s in (c, a, b))


def guide_cards():
    out = ""
    for g in GUIDES:
        i = g["id"]
        out += (f'<article class="gcard"><a class="pola" href="#guide-{i}" data-track="guides-couverture-{i}"><div class="ph"><img src="guides/{i}/01-s.webp" alt="Couverture du guide" loading="lazy"></div><div class="pc"></div></a>'
                f'<span class="eb" style="margin-top:28px">{{{{{g["seance"]}}}}}</span><h3>{{{{{g["titre"]}}}}}</h3><p class="sub">{{{{{g["sous"]}}}}}</p>'
                f'<div class="ctas"><a class="btn ink" href="#guide-{i}" data-track="guides-lire-{i}">{{{{Lire en ligne||Read online}}}} <span class="ar">→</span></a>'
                f'<a class="btn ghost" href="{g["pdf"]}" download data-track="guides-pdf-{i}">PDF · {g["pages"]} pages · {g["taille"]}</a></div></article>\n')
    return out


def readers():
    out = ""
    for g in GUIDES:
        i, n = g["id"], g["pages"]
        figs = "".join(f'<figure class="rd-p" data-i="{k}"><img src="guides/{i}/{k:02d}-s.webp" data-hd="guides/{i}/{k:02d}.webp" width="1000" height="563" alt="Page {k}"{" loading=\"lazy\"" if k > 2 else ""}><figcaption>{k}</figcaption></figure>' for k in range(1, n + 1))
        out += f'''<main class="page reader" id="p-guide-{i}">
<div class="rd-bar"><div class="wrap">
  <a class="btn ghost sm" href="#guides" data-track="lecteur-retour">←<span class="lbl"> {{{{Guides||Guides}}}}</span></a>
  <div class="rd-t"><b>{{{{{g["titre"]}}}}}</b><span><span class="lbl">Page </span><span class="cur">1</span> / {n}</span></div>
  <div class="rd-z" role="group" aria-label="Zoom"><button type="button" aria-label="Plus petit">−</button><button type="button" aria-label="Plus grand">+</button></div>
  <button class="btn ink sm rd-full" type="button" data-track="lecteur-plein-ecran-{i}">{{{{Plein écran||Full screen}}}}</button>
  <a class="btn ghost sm dl" href="{g["pdf"]}" download data-track="lecteur-pdf-{i}">PDF <span class="lbl">· {g["taille"]}</span></a>
</div></div>
<div class="rd-scroll"><div class="wrap"><p class="rd-tip">{{{{Touchez une page pour l'ouvrir en grand et zoomer.||Tap a page to open it full size and zoom.}}}}</p></div><div class="rd-list">{figs}</div></div>
</main>
'''
    return out


def team():
    out = ""
    for fr, en, nom, co in BUREAU:
        ph = PHOTOS.get(nom)
        img = (f'<div class="ph"><img src="img/bureau_{ph}.jpg" alt="{nom}" loading="lazy"></div>' if ph
               else '<div class="ph logo"><img src="img/logo_munint_hd.webp" alt="" loading="lazy"></div>')
        c = f'<p class="co">{{{{{co}}}}}</p>' if co else ""
        out += f'<div class="pola">{img}<div class="pc"><span class="role">{{{{{fr}||{en}}}}}</span><h4>{nom}</h4>{c}</div></div>\n'
    return out


t = open(os.path.join(ICI, "template.html")).read()
t = (t.replace("[[ICON_WA]]", ICON["wa"])
      .replace("[[MARQ]]", "".join(f"<span>{d}</span>" for d in DELEGATIONS))
      .replace("[[FAN]]", fan())
      .replace("[[GALLERY]]", gallery())
      .replace("[[GUIDE_CARDS]]", guide_cards())
      .replace("[[READERS]]", readers())
      .replace("[[TEAM]]", team())
      .replace("[[CHANS]]", chans()))
t = t.replace("[[CONTACT3]]", contact3("menu"))

for cle, url in LIENS.items():
    if url:
        t = t.replace(f'data-lien="{cle}"', f'href="{url}" target="_blank" rel="noopener"')
    else:
        t = re.sub(rf'<a [^>]*data-lien="{cle}"[^>]*>.*?</a>', "", t, flags=re.S)

t = re.sub(r"\{\{(.*?)\|\|(.*?)\}\}", lambda m: f'<span class="fr">{m.group(1)}</span><span class="en">{m.group(2)}</span>', t, flags=re.S)
head, rest = t.split("<body", 1)
body, script = rest.split("<script>", 1)
body = re.sub(r">([^<]*)<", lambda m: ">" + m.group(1).replace("'", "’") + "<", body)
t = head + "<body" + body + "<script>" + script

assert "{{" not in t and "[[" not in t and "data-lien" not in t, "un marqueur n'a pas été remplacé"
open(os.path.join(SITE, "index.html"), "w").write(t)
print(len(t), "octets")
