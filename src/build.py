import os, re

ICI = os.path.dirname(os.path.abspath(__file__))

# ===================== DONNÉES (à modifier ici) =====================

# Liens des boutons. Laisser "" = le bouton est masqué sur le site.
LIENS = {
    "instagram": "",
    "whatsapp": "",
    "bde": "",
}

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

# Photos (fichier site/img/bureau_<nom>.jpg). Absent = logo à la place.
PHOTOS = {"Lou Dixneuf": "lou", "Mathieu Viala": "mathieu", "Timothée Truong": "timothee",
          "Violette Milian": "violette", "Marwa Ouaboun": "marwa"}

# Citations "FR||EN". Absent = pas de citation affichée.
CITATIONS = {}

# ====================================================================

t = open(os.path.join(ICI, "template.html")).read()

cards = ""
for fr, en, nom, co in BUREAU:
    c = f'<div class="co">{{{{{co}}}}}</div>' if co else ""
    ph = PHOTOS.get(nom)
    pp = (f'<div class="pp has"><img class="pic" src="img/bureau_{ph}.jpg" alt="{nom}"></div>' if ph
          else '<div class="pp"><img src="img/logo_munint_white.png" alt=""></div>')
    q = f'<q>{{{{{CITATIONS[nom]}}}}}</q>' if nom in CITATIONS else ""
    cards += f'''<div class="member">{pp}
<span class="role">{{{{{fr}||{en}}}}}</span><h4>{nom}</h4>{c}{q}</div>
'''
t = t.replace("[[TEAM]]", cards)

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

assert "{{" not in t and "data-lien" not in t and 'class="todo"' not in t
open(os.path.join(ICI, "..", "site", "index.html"), "w").write(t)
print(len(t))
