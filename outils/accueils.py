#!/usr/bin/env python3
"""Génère les 6 propositions de page d'accueil Matrismile.

Sorties :
- theme/matrismile/parts/header-N.html, footer-N.html (en-tête avec le menu réel, pied de page)
- plugin/matrismile-demo/content/accueil-N.html (contenu en blocs WordPress, éditable)
- theme/matrismile/assets/logos/ et /mnt/project-files/logos/ (logos SVG)
- /tmp/prev/pN.html (aperçu local hors WordPress)

Usage : python3 outils/accueils.py
"""
import sys
from html import escape
from pathlib import Path

import contenu as C
import logos as L
from blocs import boutons, brut, details, groupe, h, image, liste, p
from communs import entete, icone, initiales, pied

RACINE = Path(__file__).resolve().parent.parent
THEME = RACINE / "theme" / "matrismile"
CONTENU = RACINE / "plugin" / "matrismile-demo" / "content"

NOTE_PHOTOS = '<p class="note-illustration">Proposition de mise en page : photos d\'illustration libres de droits, à remplacer par celles du cabinet.</p>'


def lien_fleche(label, url, classe="lien-fleche"):
    return p(f'<a class="{classe}" href="{url}">{escape(label)}</a>')


def chiffre_html(n, label, classe_n="chiffre__n"):
    return f'<strong class="{classe_n} compteur">{n}</strong> <span>{escape(label)}</span>'


def faq_blocs():
    return [details(escape(q), r) for q, r in C.FAQ]


def infos_liste(classe="infos__liste"):
    items = []
    for label, val in C.INFOS:
        v = escape(val)
        if label == "Téléphone":
            v = f'<a href="{C.TEL_URL}">{v}</a>'
        elif label == "E-mail":
            v = f'<a href="{C.MAIL_URL}">{v}</a>'
        elif label in ("Horaires", "Accès"):
            v += ' <mark class="a-confirmer">[à confirmer]</mark>'
        items.append(f'<span class="infos__label">{label}</span> <span class="infos__val">{v}</span>')
    return liste(items, classe)


def carte_html(classe="carte"):
    return brut(f'<div class="{classe}"><iframe title="Plan d\'accès au cabinet Matrismile, 23 rue Félix Guyon à Saint-Denis" '
                f'src="{C.CARTE_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>')


def btn_rdv_final():
    return boutons([("Appeler le cabinet", C.TEL_URL, None), ("Écrire au secrétariat", C.MAIL_URL, "is-style-outline"),
                    ("Nouveaux patients", "/nouveaux-patients/", "is-style-outline")])


def insec(t):
    """Empêche la coupure de « Saint-Denis » et « La Réunion » en fin de ligne (balisage seulement)."""
    return t.replace("Saint-Denis", '<span class="insecable">Saint-Denis</span>')


def h1_avec_accent():
    return h(insec('Cabinet dentaire Matrismile, <em>au cœur de Saint-Denis de La Réunion</em>'), 1)


def equipe_une(pfx, nom_section, titre="Les praticiens du cabinet", surtitre=None, lien="fleche"):
    """Module équipe : vignettes de portraits à gauche, fiche du praticien à la une à droite (survol ou clic)."""
    vignettes, fiches = [], []
    for i, n in enumerate(C.PRATICIENS):
        vignettes.append(f'<li><button type="button" class="equipe-une__vignette" data-fiche="{i}"><span class="equipe-une__cadre"><img src="{C.portrait(C.PORTRAIT_UNIQUE, 320, 400)}" alt=""></span><span class="equipe-une__nom">{escape(n)}</span></button></li>')
        fiches.append(f'<article class="equipe-une__fiche" data-fiche="{i}"{"" if i == 0 else " hidden"}><img class="equipe-une__photo" src="{C.portrait(C.PORTRAIT_UNIQUE, 720, 860)}" alt="" loading="lazy">'
                      f'<div class="equipe-une__texte"><p class="equipe-une__role">Chirurgien-dentiste</p><h3>{escape(n)}</h3>'
                      f'<p>Formation et parcours : <mark class="a-confirmer">[à compléter avec le cabinet]</mark></p>'
                      f'<p class="equipe-une__lien"><a class="lien-fleche" href="/equipe/">Voir la présentation</a></p></div></article>')
    tete = [p("L'équipe", surtitre)] if surtitre else []
    action = lien_fleche(*C.EQUIPE_BTN) if lien == "fleche" else boutons([(C.EQUIPE_BTN[0], C.EQUIPE_BTN[1], "is-style-outline")])
    return groupe([
        groupe(tete + [h(titre), p(escape(C.EQUIPE_TXT)), brut(f'<ul class="equipe-une__vignettes" role="list">{"".join(vignettes)}</ul>'), action], "equipe-une__intro"),
        brut(f'<div class="equipe-une__fiches">{"".join(fiches)}</div>'),
    ], f"{pfx}-equipe equipe-une dedans", "section", nom_section)


# =====================================================================================
# 1. SOBRE MINÉRAL
# =====================================================================================

def proposition_1():
    ph = C.photo
    m = []
    # 1. Ouverture
    m.append(groupe([
        groupe([
            p(f'<span class="pastille__point"></span>{C.PASTILLE}', "pastille"),
            h1_avec_accent(),
            p(escape(C.HERO_TXT), "chapo"),
            boutons([("Prendre rendez-vous", "/nouveaux-patients/", None), (f"Appeler le {C.TEL}", C.TEL_URL, "is-style-outline")]),
        ], "p1-ouverture__texte"),
        image(C.portrait("1770134223774-13b735e29201", 900, 1125), "Une chirurgienne-dentiste souriante, en tenue de soin", "p1-ouverture__photo"),
        brut('<p class="p1-ouverture__geant" aria-hidden="true">matrismile</p>'),
    ], "p1-ouverture", "section", "1. Ouverture"))

    # 2. Prendre rendez-vous en 3 étapes
    etapes = [groupe([p(str(i + 1), "p1-etape__n"), p(escape(t), "p1-etape__t")], "p1-etape") for i, t in enumerate(C.RDV_ETAPES)]
    m.append(groupe([
        groupe([
            h(C.RDV_H2),
            brut(f'<button class="copier" type="button" data-copier="{C.MAIL}">{icone("copier", "ico", 18)}<span>Copier l’adresse e-mail</span></button>'),
            boutons([("Écrire au secrétariat", C.MAIL_RDV_URL, "is-style-outline")]),
        ], "p1-rdv__tete"),
        groupe(etapes, "p1-rdv__etapes"),
    ], "p1-rdv dedans", "section", "2. Prendre rendez-vous en 3 étapes"))

    # 3. Nouveaux patients
    m.append(groupe([
        image(ph(C.PH["attente"], 1000), "L'espace d'accueil du cabinet", "p1-np__photo"),
        groupe([h(insec(escape(C.NP_H2))), p(escape(C.NP_TXT)), lien_fleche(*C.NP_BTN)], "p1-np__texte"),
    ], "p1-np dedans", "section", "3. Nouveaux patients"))

    # 4. Une prise en charge globale
    m.append(groupe([
        h(escape(C.GLOBAL_H2), 2, "p1-global__titre"),
        groupe([p(escape(C.GLOBAL_TXT), "p1-global__txt"), lien_fleche(*C.GLOBAL_BTN)], "p1-global__corps"),
        liste([chiffre_html(n, l) for n, l in C.CHIFFRES], "p1-chiffres"),
        brut('<div class="p1-bande">' + "".join(f'<figure class="p1-bande__photo"><img src="{ph(C.PH[k], 800)}" alt="{escape(a)}" loading="lazy"></figure>' for k, a in [("cabinet", "Une salle de soins du cabinet"), ("duo", "Un praticien et son assistante au fauteuil"), ("fauteuil_blanc", "Un fauteuil de soins")]) + '</div>'),
    ], "p1-global dedans", "section", "4. Une prise en charge globale"))

    # 5. Nos soins (index éditorial)
    lignes = []
    apercus = ["levres", "prothese", "miroir", "implant", "examen", "soin"]
    for k, (nom, desc, url, ico) in enumerate(C.SOINS):
        lignes.append(groupe([
            brut(icone(ico, "ico p1-soin__ico", 28) + f'<img class="p1-soin__apercu" src="{ph(C.PH[apercus[k]], 520)}" alt="">'),
            h(f'<a href="{url}">{escape(nom)}</a>', 3, "p1-soin__nom"),
            p(escape(desc[0].upper() + desc[1:]), "p1-soin__desc"),
            brut(icone("fleche", "ico p1-soin__fleche", 22)),
        ], "p1-soin"))
    m.append(groupe([
        groupe([h(insec(escape(C.SOINS_H2))), lien_fleche(*C.SOINS_BTN)], "p1-soins__tete"),
        groupe(lignes, "p1-soins__liste"),
    ], "p1-soins dedans", "section", "5. Nos soins"))

    # 6. L'équipe : portraits (génériques en attendant la séance photo)
    cartes = "".join(
        f'<li class="p1-portrait"><span class="p1-portrait__photo"><img src="https://images.unsplash.com/photo-{C.PORTRAITS[i]}?w=480&h=600&fit=crop&crop=faces&q=75&auto=format" alt="" loading="lazy"></span>'
        f'<span class="p1-portrait__nom">{escape(n)}</span><span class="p1-portrait__role">Chirurgien-dentiste</span></li>'
        for i, n in enumerate(C.PRATICIENS))
    m.append(groupe([
        groupe([
            groupe([h(C.EQUIPE_H2), p(escape(C.EQUIPE_TXT)), boutons([(C.EQUIPE_BTN[0], C.EQUIPE_BTN[1], "is-style-outline")])], "p1-equipe__texte"),
            groupe([brut(f'<ul class="p1-portraits">{cartes}</ul>'), None], "p1-equipe__visages"),
        ], "p1-equipe__dedans dedans"),
    ], "p1-equipe", "section", "6. L'équipe"))

    # 7. Équipements : parcours qui se déroule au défilement
    photos = [("scan", "Empreinte optique sur écran"), ("ecran", "Un praticien présente une modélisation à l'écran"),
              ("prothese", "Une pièce prothétique réalisée sur mesure"), ("levres", "Un sourire après la pose")]
    vignettes = "".join(f'<img src="{ph(C.PH[k], 900)}" alt="{escape(a)}" data-vignette="{i + 1}" loading="lazy">' for i, (k, a) in enumerate(photos))
    pas = [groupe([p(f"{i + 1}", "p1-pas__n"), h(escape(t), 3), p(escape(d[0].upper() + d[1:]))], "p1-pas parcours__etape") for i, (t, d) in enumerate(C.EQUIP_ETAPES)]
    m.append(groupe([
        groupe([h(escape(C.EQUIP_H2)), brut(f'<div class="p1-parcours__images">{vignettes}</div>'), lien_fleche(*C.EQUIP_BTN)], "p1-parcours__fixe"),
        groupe(pas, "p1-parcours__pas"),
    ], "p1-parcours parcours dedans", "section", "7. Équipements, de l'empreinte à la pose"))

    # 8. Infos pratiques et accès
    m.append(groupe([
        groupe([h(insec(escape(C.INFOS_H2))), p("Cabinet dentaire Matrismile", "p1-infos__nom"), infos_liste(),
                boutons([("Itinéraire", C.ITINERAIRE, None), ("Appeler", C.TEL_URL, "is-style-outline"), ("Écrire", C.MAIL_URL, "is-style-outline")])], "p1-infos__texte"),
        carte_html("p1-carte carte"),
    ], "p1-infos dedans", "section", "8. Infos pratiques et accès"))

    # 9. Questions fréquentes
    m.append(groupe([h(C.FAQ_H2), groupe(faq_blocs(), "faq__liste")], "p1-faq faq dedans", "section", "9. Questions fréquentes"))

    # 10. Prendre rendez-vous (fin de page)
    m.append(groupe([groupe([h(escape(C.FIN_H2)), p(escape(C.FIN_TXT)), btn_rdv_final()], "p1-fin__dedans")],
                    "p1-fin", "section", "10. Prendre rendez-vous"))
    return "\n\n".join(m)



# =====================================================================================
# 2. NUIT
# =====================================================================================

def proposition_2():
    ph = C.photo
    m = []
    mosaique = [("cabinet", "Une salle de soins du cabinet"), ("duo", "Deux praticiens au fauteuil"),
                ("echange", "Un praticien échange avec une patiente"), ("fauteuil", "Un fauteuil de soins"),
                ("ecran", "Un praticien présente un plan de traitement à l'écran")]
    imgs = "".join(f'<figure class="p2-mosaique__{i + 1}"><img src="{ph(C.PH[k], 1400 if i == 2 else 700)}" alt="{escape(a)}"></figure>' for i, (k, a) in enumerate(mosaique))
    m.append(groupe([
        groupe([
            p(C.PASTILLE, "pastille"),
            h1_avec_accent(),
            p(escape(C.HERO_TXT), "chapo"),
            boutons([("Prendre rendez-vous", "/nouveaux-patients/", None), (f"Appeler le {C.TEL}", C.TEL_URL, "is-style-outline")]),
        ], "p2-ouverture__texte"),
        brut(f'<div class="p2-ouverture__fond" aria-hidden="true"><img src="{ph(C.PH["soin"], 2000)}" alt=""></div>'),
        brut(f'<div class="p2-mosaique" data-apparition>{imgs}</div>'),
    ], "p2-ouverture", "section", "1. Ouverture"))

    chiffres_romains = ["I", "II", "III"]
    etapes = [groupe([p(chiffres_romains[i], "p2-etape__n"), p(escape(t))], "p2-etape") for i, t in enumerate(C.RDV_ETAPES)]
    m.append(groupe([
        groupe([h(C.RDV_H2), brut(f'<button class="copier" type="button" data-copier="{C.MAIL}">{icone("copier", "ico", 18)}<span>Copier l’adresse e-mail</span></button>')], "p2-rdv__tete"),
        groupe(etapes, "p2-rdv__etapes"),
        boutons([("Écrire au secrétariat", C.MAIL_RDV_URL, "is-style-outline")]),
    ], "p2-rdv dedans", "section", "2. Prendre rendez-vous en 3 étapes"))

    m.append(groupe([
        groupe([h(insec(escape(C.NP_H2))), p(escape(C.NP_TXT)), boutons([(C.NP_BTN[0], C.NP_BTN[1], None)])], "p2-np__texte"),
        image(ph(C.PH["attente"], 1000), "L'espace d'accueil du cabinet", "p2-np__photo"),
    ], "p2-np dedans", "section", "3. Nouveaux patients"))

    m.append(groupe([groupe([
        h(escape(C.GLOBAL_H2)),
        p(escape(C.GLOBAL_TXT), "p2-global__txt"),
        liste([chiffre_html(n, l) for n, l in C.CHIFFRES], "p2-chiffres"),
        boutons([(C.GLOBAL_BTN[0], C.GLOBAL_BTN[1], "is-style-outline")]),
    ], "p2-global__dedans dedans")], "p2-global", "section", "4. Une prise en charge globale"))

    tuiles_ph = {"esthetique": "sourire", "prothese-fixe": "prothese", "prothese-amovible": "examen", "implant": "implant", "gencive": "miroir", "canal": "radio"}
    tuiles = []
    for nom, desc, url, ico in C.SOINS:
        tuiles.append(groupe([
            image(ph(C.PH[tuiles_ph[ico]], 800), "", "p2-tuile__photo"),
            groupe([h(f'<a href="{url}">{escape(nom)}</a>', 3), p(escape(desc[0].upper() + desc[1:]))], "p2-tuile__texte"),
        ], "p2-tuile"))
    m.append(groupe([
        groupe([h(insec(escape(C.SOINS_H2))), lien_fleche(*C.SOINS_BTN)], "p2-soins__tete"),
        groupe(tuiles, "p2-tuiles"),
    ], "p2-soins dedans", "section", "5. Nos soins"))

    m.append(equipe_une("p2", "6. L'équipe", lien="bouton"))

    icos = ["camera", "ecran", "usinage", "pose"]
    pas = [groupe([brut(f'<span class="p2-pas__ico">{icone(icos[i], "ico", 22)}</span>'), groupe([p(f"0{i + 1}", "p2-pas__n"), h(escape(t), 3), p(escape(d[0].upper() + d[1:]))], "p2-pas__texte")], "p2-pas parcours__etape") for i, (t, d) in enumerate(C.EQUIP_ETAPES)]
    vues = [("scan", "Empreinte optique affichée sur une tablette"), ("ecran", "Un praticien présente une modélisation à l'écran"), ("prothese", "Une pièce prothétique réalisée sur mesure"), ("levres", "Un sourire après la pose")]
    m.append(groupe([
        groupe([h(escape(C.EQUIP_H2)),
                brut('<div class="p2-equip__photo">' + "".join(f'<img src="{ph(C.PH[k], 900)}" alt="{escape(a)}" data-vignette="{i + 1}" loading="lazy">' for i, (k, a) in enumerate(vues)) + '<span class="parcours__jauges" aria-hidden="true"></span></div>'),
                lien_fleche(*C.EQUIP_BTN)], "p2-equip__tete"),
        groupe(pas, "p2-frise"),
    ], "p2-equip parcours parcours--interactif dedans", "section", "7. Équipements, de l'empreinte à la pose"))

    m.append(groupe([
        groupe([h(insec(escape(C.INFOS_H2))), infos_liste(),
                boutons([("Itinéraire", C.ITINERAIRE, None), ("Appeler", C.TEL_URL, "is-style-outline"), ("Écrire", C.MAIL_URL, "is-style-outline")])], "p2-infos__texte"),
        carte_html("p2-carte carte"),
    ], "p2-infos dedans", "section", "8. Infos pratiques et accès"))

    m.append(groupe([h(C.FAQ_H2), groupe(faq_blocs(), "faq__liste")], "p2-faq faq dedans", "section", "9. Questions fréquentes"))

    m.append(groupe([
        image(ph(C.PH["fauteuil_blanc"], 1800), "", "p2-fin__fond"),
        groupe([h(escape(C.FIN_H2)), p(escape(C.FIN_TXT)), btn_rdv_final()], "p2-fin__texte"),
    ], "p2-fin", "section", "10. Prendre rendez-vous"))
    return "\n\n".join(m)


# =====================================================================================
# 3. LAGON MODERNE
# =====================================================================================

def proposition_3():
    ph = C.photo
    m = []
    m.append(groupe([
        image(ph(C.PH["soin"], 2000), "Un chirurgien-dentiste au fauteuil, en plein soin", "p3-ouverture__fond"),
        groupe([
            p(f'<span class="pastille__point"></span>{C.PASTILLE}', "pastille"),
            h1_avec_accent(),
            p(escape(C.HERO_TXT), "chapo"),
            boutons([("Prendre rendez-vous", "/nouveaux-patients/", None), (f"Appeler le {C.TEL}", C.TEL_URL, "is-style-outline")]),
        ], "p3-ouverture__texte"),
    ], "p3-ouverture", "section", "1. Ouverture"))

    icos = ["tel", "mail", "horloge"]
    etapes = [groupe([brut(f'<span class="p3-etape__ico">{icone(icos[i], "ico", 22)}</span>'), p(escape(t))], "p3-etape") for i, t in enumerate(C.RDV_ETAPES)]
    m.append(groupe([groupe([
        groupe([h(C.RDV_H2), brut(f'<button class="copier" type="button" data-copier="{C.MAIL}">{icone("copier", "ico", 18)}<span>Copier l’adresse e-mail</span></button>'),
                boutons([("Écrire au secrétariat", C.MAIL_RDV_URL, None)])], "p3-rdv__tete"),
        groupe(etapes, "p3-rdv__etapes"),
    ], "p3-rdv__carte")], "p3-rdv dedans", "section", "2. Prendre rendez-vous en 3 étapes"))

    m.append(groupe([
        image(ph(C.PH["attente"], 1000), "L'espace d'accueil du cabinet", "p3-np__photo"),
        groupe([h(insec(escape(C.NP_H2))), p(escape(C.NP_TXT)), boutons([(C.NP_BTN[0], C.NP_BTN[1], None)])], "p3-np__texte"),
    ], "p3-np dedans", "section", "3. Nouveaux patients"))

    m.append(groupe([groupe([
        groupe([h(escape(C.GLOBAL_H2)), p(escape(C.GLOBAL_TXT)), boutons([(C.GLOBAL_BTN[0], C.GLOBAL_BTN[1], None)])], "p3-global__texte"),
        liste([chiffre_html(n, l) for n, l in C.CHIFFRES], "p3-chiffres"),
    ], "p3-global__dedans dedans")], "p3-global", "section", "4. Une prise en charge globale"))

    cartes = []
    for nom, desc, url, ico in C.SOINS:
        cartes.append(groupe([
            brut(f'<span class="p3-carte__ico">{icone(ico, "ico", 30)}</span>'),
            h(f'<a href="{url}">{escape(nom)}</a>', 3),
            p(escape(desc[0].upper() + desc[1:])),
            brut(f'<span class="p3-carte__fleche">{icone("fleche", "ico", 20)}</span>'),
        ], "p3-carte"))
    m.append(groupe([
        groupe([h(insec(escape(C.SOINS_H2))), lien_fleche(*C.SOINS_BTN)], "p3-soins__tete"),
        groupe(cartes, "p3-cartes"),
    ], "p3-soins dedans", "section", "5. Nos soins"))

    m.append(equipe_une("p3", "6. L'équipe", lien="bouton"))

    photos = ["scan", "ecran", "prothese", "levres"]
    panneaux = []
    for i, (t, d) in enumerate(C.EQUIP_ETAPES):
        panneaux.append(groupe([
            image(ph(C.PH[photos[i]], 900), "", "p3-panneau__photo"),
            groupe([p(f"{i + 1}", "p3-panneau__n"), h(escape(t), 3), p(escape(d[0].upper() + d[1:]))], "p3-panneau__texte"),
        ], "p3-panneau"))
    m.append(groupe([
        groupe([h(escape(C.EQUIP_H2)), lien_fleche(*C.EQUIP_BTN)], "p3-equip__tete"),
        groupe(panneaux, "p3-panneaux"),
    ], "p3-equip dedans", "section", "7. Équipements, de l'empreinte à la pose"))

    m.append(groupe([
        carte_html("p3-carte-plan carte"),
        groupe([h(insec(escape(C.INFOS_H2))), infos_liste(),
                boutons([("Itinéraire", C.ITINERAIRE, None), ("Appeler", C.TEL_URL, "is-style-outline"), ("Écrire", C.MAIL_URL, "is-style-outline")])], "p3-infos__texte"),
    ], "p3-infos dedans", "section", "8. Infos pratiques et accès"))

    m.append(groupe([h(C.FAQ_H2), groupe(faq_blocs(), "faq__liste")], "p3-faq faq dedans", "section", "9. Questions fréquentes"))

    m.append(groupe([groupe([h(escape(C.FIN_H2)), p(escape(C.FIN_TXT)), btn_rdv_final()], "p3-fin__dedans")], "p3-fin dedans", "section", "10. Prendre rendez-vous"))
    return "\n\n".join(m)


# =====================================================================================
# 4. COMPLET ET INTERACTIF
# =====================================================================================

def proposition_4():
    ph = C.photo
    m = []
    m.append(groupe([
        groupe([
            p(f'<span class="pastille__point"></span>{C.PASTILLE}', "pastille"),
            h1_avec_accent(),
            p(escape(C.HERO_TXT), "chapo"),
            boutons([("Prendre rendez-vous", "/nouveaux-patients/", None), (f"Appeler le {C.TEL}", C.TEL_URL, "is-style-outline")]),
        ], "p4-ouverture__texte"),
        image(ph(C.PH["echange"], 1200), "Un praticien échange avec une patiente dans une salle de soins lumineuse", "p4-ouverture__photo"),
        brut('<ul class="p4-reperes">'
             f'<li>{icone("horloge", "ico", 26)}<span><strong>Du lundi au vendredi</strong>de 8 h à 17 h 30</span></li>'
             f'<li>{icone("tel", "ico", 26)}<span><strong><a href="{C.TEL_URL}">{C.TEL}</a></strong>Secrétariat, aux heures d\'ouverture</span></li>'
             f'<li>{icone("urgence", "ico", 26)}<span><strong><a href="/urgences-dentaires/">Une urgence ?</a></strong>Que faire, et qui appeler</span></li>'
             '</ul>'),
    ], "p4-ouverture dedans", "section", "1. Ouverture"))

    etapes = [groupe([p(str(i + 1), "p4-etape__n"), p(escape(t))], "p4-etape") for i, t in enumerate(C.RDV_ETAPES)]
    m.append(groupe([
        groupe([h(C.RDV_H2), groupe([brut(f'<button class="copier" type="button" data-copier="{C.MAIL}">{icone("copier", "ico", 18)}<span>Copier l’adresse e-mail</span></button>'),
                                     boutons([("Écrire au secrétariat", C.MAIL_RDV_URL, None)])], "p4-rdv__actions")], "p4-rdv__tete"),
        groupe(etapes, "p4-rdv__etapes"),
    ], "p4-rdv dedans", "section", "2. Prendre rendez-vous en 3 étapes"))

    m.append(groupe([
        image(ph(C.PH["attente"], 1000), "L'espace d'accueil du cabinet", "p4-np__photo"),
        groupe([h(insec(escape(C.NP_H2))), p(escape(C.NP_TXT)), boutons([(C.NP_BTN[0], C.NP_BTN[1], None)])], "p4-np__texte"),
    ], "p4-np dedans", "section", "3. Nouveaux patients"))

    m.append(groupe([groupe([
        groupe([h(escape(C.GLOBAL_H2)), p(escape(C.GLOBAL_TXT)), lien_fleche(*C.GLOBAL_BTN)], "p4-global__texte"),
        liste([chiffre_html(n, l) for n, l in C.CHIFFRES], "p4-chiffres"),
    ], "p4-global__dedans dedans")], "p4-global", "section", "4. Une prise en charge globale"))

    tuiles_ph = {"esthetique": "sourire", "prothese-fixe": "prothese", "prothese-amovible": "examen", "implant": "implant", "gencive": "miroir", "canal": "radio"}
    panneaux = []
    for nom, desc, url, ico in C.SOINS:
        panneaux.append(groupe([
            brut(f'<span class="onglets__ico" hidden>{icone(ico, "ico", 26)}</span>'),
            groupe([h(escape(nom), 3), p(escape(desc[0].upper() + desc[1:])), boutons([("En savoir plus", url, None)])], "onglets__texte"),
            image(ph(C.PH[tuiles_ph[ico]], 900), "", "onglets__photo"),
        ], "onglets__panneau"))
    m.append(groupe([
        groupe([h(insec(escape(C.SOINS_H2))), lien_fleche(*C.SOINS_BTN)], "p4-soins__tete"),
        groupe(panneaux, "onglets"),
    ], "p4-soins dedans", "section", "5. Nos soins"))

    cartes = "".join(f'<li class="p4-membre"><span class="p4-membre__visage"><img src="{C.portrait(C.PORTRAITS[i], 480, 480)}" alt="" loading="lazy"></span><strong>{escape(n)}</strong><span>Chirurgien-dentiste</span></li>' for i, n in enumerate(C.PRATICIENS))
    cartes += f'<li class="p4-membre p4-membre--equipe"><span class="p4-membre__visage"><img src="{C.portrait(C.PORTRAIT_UNIQUE, 480, 480)}" alt="" loading="lazy"></span><strong>Assistantes et secrétariat</strong><span>Reine-Claude et l\'équipe d\'accueil</span></li>'
    m.append(groupe([
        groupe([groupe([h(C.EQUIPE_H2), p(escape(C.EQUIPE_TXT))], "p4-equipe__intro"),
                brut(f'<div class="p4-fleches"><button type="button" data-sens="precedent" aria-label="Précédent">{icone("fleche", "ico", 20)}</button><button type="button" data-sens="suivant" aria-label="Suivant">{icone("fleche", "ico", 20)}</button></div>')], "p4-equipe__tete"),
        brut(f'<div class="defilement__piste"><ul class="p4-membres">{cartes}</ul></div>'),
        groupe([lien_fleche(*C.EQUIPE_BTN)], "p4-equipe__pied"),
    ], "p4-equipe dedans defilement", "section", "6. L'équipe").replace('<section class="wp-block-group p4-equipe dedans defilement">', '<section class="wp-block-group p4-equipe dedans defilement">', 1))

    icos = ["camera", "ecran", "usinage", "pose"]
    pas = [groupe([brut(f'<span class="p4-pas__ico">{icone(icos[i], "ico", 24)}</span>'), groupe([h(escape(t), 3), p(escape(d[0].upper() + d[1:]))], "p4-pas__texte")], "p4-pas parcours__etape") for i, (t, d) in enumerate(C.EQUIP_ETAPES)]
    m.append(groupe([
        groupe([h(escape(C.EQUIP_H2)), brut('<div class="p4-equip__photo">' + "".join(f'<img src="{ph(C.PH[k], 900)}" alt="{escape(a)}" data-vignette="{i + 1}" loading="lazy">' for i, (k, a) in enumerate([("scan", "Empreinte optique affichée sur une tablette"), ("ecran", "Un praticien présente une modélisation à l'écran"), ("prothese", "Une pièce prothétique réalisée sur mesure"), ("levres", "Un sourire après la pose")])) + '<span class="p4-equip__compteur" aria-hidden="true"></span></div>'), lien_fleche(*C.EQUIP_BTN)], "p4-equip__tete"),
        groupe(pas, "p4-frise"),
    ], "p4-equip parcours dedans", "section", "7. Équipements, de l'empreinte à la pose"))

    jours = [("Lundi", 1), ("Mardi", 2), ("Mercredi", 3), ("Jeudi", 4), ("Vendredi", 5), ("Samedi", 6), ("Dimanche", 0)]
    tableau = "".join(f'<tr data-jour="{n}"><th scope="row">{j}</th><td>{"8 h – 17 h 30" if n in range(1, 6) else "Fermé"}</td></tr>' for j, n in jours)
    m.append(groupe([
        groupe([h(insec(escape(C.INFOS_H2))), infos_liste(),
                boutons([("Itinéraire", C.ITINERAIRE, None), ("Appeler", C.TEL_URL, "is-style-outline"), ("Écrire", C.MAIL_URL, "is-style-outline")])], "p4-infos__texte"),
        groupe([carte_html("p4-carte carte"), brut(f'<table class="p4-horaires"><caption>Horaires d\'ouverture <mark class="a-confirmer">[à confirmer]</mark></caption><tbody>{tableau}</tbody></table>')], "p4-infos__cote"),
    ], "p4-infos dedans", "section", "8. Infos pratiques et accès"))

    m.append(groupe([groupe([h(C.FAQ_H2), p("Une autre question ? Le secrétariat vous répond au 02 62 20 31 38.", "p4-faq__aide")], "p4-faq__tete"), groupe(faq_blocs(), "faq__liste")], "p4-faq faq dedans", "section", "9. Questions fréquentes"))

    m.append(groupe([groupe([h(escape(C.FIN_H2)), p(escape(C.FIN_TXT)), btn_rdv_final()], "p4-fin__dedans dedans")], "p4-fin", "section", "10. Prendre rendez-vous"))
    return "\n\n".join(m)



# =====================================================================================
# 5. CLARTÉ (dégradés blancs, héros photo détourée, onglets, équipe à la une)
# =====================================================================================

def proposition_5():
    ph = C.photo
    m = []
    equipe = C.PORTRAITS_B[1:5] + [C.PORTRAITS[1], C.PORTRAITS[2]]
    avatars = "".join(f'<img src="{C.portrait(equipe[i], 96, 96)}" alt="">' for i in range(4))
    m.append(groupe([
        brut('<div class="p5-brume" aria-hidden="true"><i></i><i></i><i></i></div>'),
        groupe([
            p(f'<span class="pastille__point"></span>{C.PASTILLE}', "pastille"),
            h(insec('Cabinet dentaire Matrismile, <em>au cœur de Saint-Denis de La Réunion</em>'), 1),
            p(escape(C.HERO_TXT), "chapo"),
            boutons([("Prendre rendez-vous", "/nouveaux-patients/", None), (f"Appeler le {C.TEL}", C.TEL_URL, "is-style-outline")]),
            brut(f'<div class="p5-equipe-mini"><span class="p5-avatars">{avatars}</span><span><strong>Six chirurgiens-dentistes</strong> exercent ensemble au cabinet</span></div>'),
        ], "p5-ouverture__texte"),
        brut('<div class="p5-ouverture__visuel" data-parallaxe>'
             f'<div class="p5-arche"><img src="{C.portrait("1756699279298-c89cdef354ab", 900, 1100)}" alt="Un chirurgien-dentiste souriant, en blouse"></div>'
             f'<div class="p5-flottant p5-flottant--a" data-profondeur="18">{icone("horloge", "ico", 22)}<span><strong>Du lundi au vendredi</strong>de 8 h à 17 h 30</span></div>'
             f'<div class="p5-flottant p5-flottant--b" data-profondeur="-14">{icone("pose", "ico", 22)}<span><strong>Prothèses réalisées</strong>au sein du cabinet</span></div>'
             f'<div class="p5-flottant p5-flottant--c" data-profondeur="10">{icone("lieu", "ico", 22)}<span><strong>Rue Félix Guyon</strong>centre-ville de Saint-Denis</span></div>'
             '</div>'),
    ], "p5-ouverture dedans", "section", "1. Ouverture"))

    m.append(groupe([brut(
        '<ul class="p5-atouts">'
        f'<li>{icone("esthetique", "ico", 26)}<span><strong>Six domaines de soins</strong>de l\'esthétique à l\'endodontie</span></li>'
        f'<li>{icone("camera", "ico", 26)}<span><strong>Empreinte optique</strong>sans pâte, en trois dimensions</span></li>'
        f'<li>{icone("usinage", "ico", 26)}<span><strong>Fabrication sur place</strong>couronnes et dents provisoires</span></li>'
        f'<li>{icone("urgence", "ico", 26)}<span><strong><a href="/urgences-dentaires/">Une urgence ?</a></strong>que faire, et qui appeler</span></li>'
        '</ul>')], "p5-atouts__cadre dedans", "section", "Atouts du cabinet"))

    tuiles_ph = {"esthetique": "sourire", "prothese-fixe": "prothese", "prothese-amovible": "examen", "implant": "implant", "gencive": "miroir", "canal": "radio"}
    panneaux = []
    for nom, desc, url, ico in C.SOINS:
        panneaux.append(groupe([
            brut(f'<span class="onglets__ico" hidden>{icone(ico, "ico", 22)}</span>'),
            image(ph(C.PH[tuiles_ph[ico]], 1100), "", "onglets__photo"),
            groupe([p("Nos soins", "p5-surtitre"), h(escape(nom), 3), p(escape(desc[0].upper() + desc[1:])), lien_fleche("En savoir plus", url)], "onglets__texte"),
        ], "onglets__panneau"))
    m.append(groupe([
        groupe([h(insec(escape(C.SOINS_H2))), lien_fleche(*C.SOINS_BTN)], "p5-tete"),
        groupe(panneaux, "onglets p5-onglets"),
    ], "p5-soins dedans", "section", "2. Nos soins"))

    m.append(groupe([
        groupe([
            p("Le cabinet", "p5-surtitre"),
            h(escape(C.GLOBAL_H2)), p(escape(C.GLOBAL_TXT)),
            liste([chiffre_html(n, l) for n, l in C.CHIFFRES], "p5-chiffres"),
            lien_fleche(*C.GLOBAL_BTN),
        ], "p5-global__texte"),
        groupe([
            image(ph(C.PH["ecran"], 1100), "Un praticien présente un plan de traitement à l'écran", "p5-global__photo"),
            brut(f'<div class="p5-global__carte"><span class="p5-avatars">{avatars}</span><p>Les praticiens étudient ensemble les traitements qui font appel à plusieurs disciplines.</p></div>'),
        ], "p5-global__visuel"),
    ], "p5-global dedans", "section", "3. Une prise en charge globale"))

    vignettes, fiches = [], []
    for i, n in enumerate(C.PRATICIENS):
        vignettes.append(f'<li><button type="button" class="p5-vignette" data-fiche="{i}" aria-label="{escape(n)}"><img src="{C.portrait(equipe[i], 200, 200)}" alt=""></button></li>')
        fiches.append(f'<article class="p5-fiche" data-fiche="{i}"{"" if i == 0 else " hidden"}><img class="p5-fiche__photo" src="{C.portrait(equipe[i], 720, 860)}" alt="" loading="lazy">'
                      f'<div class="p5-fiche__texte"><p class="p5-surtitre">Chirurgien-dentiste</p><h3>{escape(n)}</h3>'
                      f'<p>Formation et parcours : <mark class="a-confirmer">[à compléter avec le cabinet]</mark></p>'
                      f'<p class="p5-fiche__lien"><a class="lien-fleche" href="/equipe/">Voir la présentation</a></p></div></article>')
    m.append(groupe([
        groupe([p("L'équipe", "p5-surtitre"), h("Les praticiens du cabinet"), p(escape(C.EQUIPE_TXT)),
                brut(f'<ul class="p5-vignettes" role="list">{"".join(vignettes)}</ul>'),
                lien_fleche(*C.EQUIPE_BTN)], "p5-equipe__texte"),
        brut(f'<div class="p5-fiches" data-fiches>{"".join(fiches)}</div>'),
    ], "p5-equipe dedans", "section", "4. L'équipe"))

    icos = ["camera", "ecran", "usinage", "pose"]
    imgs = ["scan", "ecran", "prothese", "levres"]
    volets = "".join(
        f'<li class="p5-volet{" est-ouvert" if i == 0 else ""}" tabindex="0"><img src="{ph(C.PH[imgs[i]], 900)}" alt="" loading="lazy">'
        f'<div class="p5-volet__texte"><span class="p5-volet__n">0{i + 1}</span>{icone(icos[i], "ico", 22)}<h3>{escape(t)}</h3><p>{escape(d[0].upper() + d[1:])}</p></div></li>'
        for i, (t, d) in enumerate(C.EQUIP_ETAPES))
    m.append(groupe([
        groupe([h(escape(C.EQUIP_H2)), lien_fleche(*C.EQUIP_BTN)], "p5-tete"),
        brut(f'<ul class="p5-volets" data-volets>{volets}</ul>'),
    ], "p5-equip dedans", "section", "5. Équipements"))

    etapes = "".join(f'<li><span class="p5-etape__n">{i + 1}</span><p>{escape(t)}</p></li>' for i, t in enumerate(C.RDV_ETAPES))
    m.append(groupe([groupe([
        groupe([p("Rendez-vous", "p5-surtitre"), h(C.RDV_H2), p(escape(C.NP_TXT)),
                groupe([boutons([(C.NP_BTN[0], C.NP_BTN[1], None)]),
                        brut(f'<button class="copier" type="button" data-copier="{C.MAIL}">{icone("copier", "ico", 18)}<span>Copier l’adresse e-mail</span></button>')], "p5-rdv__actions")], "p5-rdv__texte"),
        brut(f'<ol class="p5-etapes apparition">{etapes}</ol>'),
    ], "p5-rdv__carte")], "p5-rdv dedans", "section", "6. Prendre rendez-vous et nouveaux patients"))

    m.append(groupe([
        groupe([h(insec(escape(C.INFOS_H2))), infos_liste(),
                boutons([("Itinéraire", C.ITINERAIRE, None), ("Écrire au secrétariat", C.MAIL_URL, "is-style-outline")])], "p5-infos__texte"),
        carte_html("p5-carte carte"),
    ], "p5-infos dedans", "section", "7. Infos pratiques et accès"))

    m.append(groupe([groupe([p("Questions", "p5-surtitre"), h(C.FAQ_H2), p("Une autre question ? Le secrétariat vous répond au 02 62 20 31 38.", "p5-faq__aide")], "p5-faq__tete"),
                     groupe(faq_blocs(), "faq__liste")], "p5-faq faq dedans", "section", "8. Questions fréquentes"))

    m.append(groupe([groupe([h(escape(C.FIN_H2)), p(escape(C.FIN_TXT)), btn_rdv_final()], "p5-fin__dedans")], "p5-fin dedans", "section", "9. Prendre rendez-vous"))
    return "\n\n".join(m)


def proposition_6():
    ph = C.photo
    m = []
    vues = [("echange", "Le cabinet", "Un praticien échange avec une patiente dans une salle de soins lumineuse"),
            ("cabinet", "Les salles de soins", "Une salle de soins claire et équipée"),
            ("sourire", "Votre sourire", "Une patiente souriante")]
    diapo = "".join(f'<img class="p6-diapo__vue" src="{ph(C.PH[k], 1700)}" alt="{escape(a)}"{"" if i == 0 else " loading=\"lazy\""}>' for i, (k, _, a) in enumerate(vues))
    m.append(groupe([
        brut(f'<div class="p6-diapo" data-diapo>{diapo}<div class="p6-diapo__voile" aria-hidden="true"></div>'
             '</div>'),
        groupe([
            p("Cabinet de chirurgiens-dentistes · Saint-Denis, La Réunion", "p6-surtitre"),
            h(insec('Cabinet dentaire Matrismile, <em>au cœur de Saint-Denis de La Réunion</em>'), 1),
            p(escape(C.HERO_TXT), "chapo"),
            groupe([
                boutons([("Prendre rendez-vous", "/nouveaux-patients/", None)]),
                brut(f'<a class="p6-appel" href="{C.TEL_URL}"><span class="p6-appel__ico">{icone("tel", "ico", 20)}</span><span><small>Le secrétariat vous répond</small><strong>{C.TEL}</strong></span></a>'),
            ], "p6-actions"),
        ], "p6-ouverture__texte dedans"),
    ], "p6-ouverture", "section", "1. Ouverture"))

    cartes = [
        ("pose", "Nouveaux patients", "Le cabinet accueille de nouveaux patients : un premier bilan complet et des explications claires.", C.NP_BTN[0], C.NP_BTN[1]),
        ("esthetique", "Six domaines de soins", "Esthétique, prothèses, implants, gencives et traitements de canal, au même endroit.", "Voir les soins", "/soins/"),
        ("horloge", "Du lundi au vendredi", "Le cabinet vous reçoit de 8 h à 17 h 30, rue Félix Guyon, en centre-ville.", "Infos pratiques", "/contact/"),
    ]
    m.append(groupe([brut('<ul class="p6-cartes">' + "".join(
        f'<li class="p6-carte"><span class="p6-carte__ico">{icone(ic, "ico", 26)}</span><h2 class="p6-carte__titre">{escape(t)}</h2><p>{escape(d)}</p><a class="lien-fleche" href="{u}">{escape(b)}</a></li>'
        for ic, t, d, b, u in cartes) + '</ul>')], "p6-cartes__cadre dedans", "section", "2. Repères"))

    m.append(equipe_une("p6", "3. L'équipe", titre="Six praticiens, <em>une même exigence</em>", surtitre="p6-surtitre"))

    tuiles_ph = {"esthetique": "sourire", "prothese-fixe": "prothese", "prothese-amovible": "examen", "implant": "implant", "gencive": "miroir", "canal": "radio"}
    photos = "".join(f'<img src="{ph(C.PH[tuiles_ph[ico]], 1000)}" alt="" loading="lazy">' for _, _, _, ico in C.SOINS)
    soins = "".join(
        f'<li><a class="p6-soin" href="{url}" data-photo="{i}"><span class="p6-soin__ico">{icone(ico, "ico", 24)}</span>'
        f'<strong>{escape(nom)}</strong><span>{escape(desc[0].upper() + desc[1:])}</span></a></li>' for i, (nom, desc, url, ico) in enumerate(C.SOINS))
    m.append(groupe([
        groupe([p("Nos soins", "p6-surtitre"), h(insec(escape(C.SOINS_H2))), lien_fleche(*C.SOINS_BTN)], "p6-soins__tete"),
        brut(f'<div class="p6-soins__corps" data-soins-photos><div class="p6-soins__photo">{photos}</div><ul class="p6-soins__liste">{soins}</ul></div>'),
    ], "p6-soins dedans", "section", "4. Nos soins"))

    m.append(groupe([groupe([
        groupe([p("Le cabinet", "p6-surtitre"), h(escape(C.GLOBAL_H2)), p(escape(C.GLOBAL_TXT)), lien_fleche(*C.GLOBAL_BTN)], "p6-global__texte"),
        liste([chiffre_html(n, l) for n, l in C.CHIFFRES], "p6-chiffres"),
    ], "p6-global__dedans dedans")], "p6-global", "section", "5. Une prise en charge globale"))

    imgs = ["scan", "ecran", "prothese", "levres"]
    pas = [groupe([p(f"0{i + 1}", "p6-pas__n"), groupe([h(escape(t), 3), p(escape(d[0].upper() + d[1:]))], "p6-pas__texte")], "p6-pas parcours__etape") for i, (t, d) in enumerate(C.EQUIP_ETAPES)]
    m.append(groupe([
        groupe([p("Équipements", "p6-surtitre"), h(escape(C.EQUIP_H2)), groupe(pas, "p6-frise"), lien_fleche(*C.EQUIP_BTN)], "p6-equip__texte"),
        brut('<div class="p6-equip__photo"><div class="parcours__jauges" aria-hidden="true"></div>' + "".join(f'<img src="{ph(C.PH[k], 900)}" alt="" data-vignette="{i + 1}" loading="lazy">' for i, k in enumerate(imgs)) + '</div>'),
    ], "p6-equip parcours parcours--interactif dedans", "section", "6. Équipements"))

    etapes = "".join(f'<li><span>{i + 1}</span><p>{escape(t)}</p></li>' for i, t in enumerate(C.RDV_ETAPES))
    m.append(groupe([groupe([
        groupe([p("Nouveaux patients", "p6-surtitre"), h(insec(escape(C.NP_H2))), p(escape(C.NP_TXT)),
                boutons([(C.NP_BTN[0], C.NP_BTN[1], None), ("Écrire au secrétariat", C.MAIL_RDV_URL, "is-style-outline")])], "p6-rdv__texte"),
        groupe([h(C.RDV_H2, 3), brut(f'<ol class="p6-etapes">{etapes}</ol>'),
                brut(f'<button class="copier" type="button" data-copier="{C.MAIL}">{icone("copier", "ico", 18)}<span>Copier l’adresse e-mail</span></button>')], "p6-rdv__etapes"),
    ], "p6-rdv__dedans dedans")], "p6-rdv", "section", "7. Nouveaux patients et rendez-vous"))

    icones_infos = {"Adresse": "lieu", "Téléphone": "tel", "E-mail": "mail", "Horaires": "horloge", "Accès": "fleche"}
    blocs_infos = []
    for label, val in C.INFOS:
        v = escape(val)
        if label == "Téléphone":
            v = f'<a href="{C.TEL_URL}">{v}</a>'
        elif label == "E-mail":
            v = f'<a href="{C.MAIL_URL}">{v}</a>'
        elif label in ("Horaires", "Accès"):
            v += ' <mark class="a-confirmer">[à confirmer]</mark>'
        blocs_infos.append(f'<li class="p6-info{" p6-info--large" if label == "Adresse" else ""}"><span class="p6-info__ico">{icone(icones_infos[label], "ico", 20)}</span>'
                           f'<span><small>{label}</small><span>{v}</span></span></li>')
    m.append(groupe([
        groupe([p("Accès", "p6-surtitre"), h(insec(escape(C.INFOS_H2)))], "p6-infos__tete"),
        groupe([
            carte_html("p6-plan carte"),
            groupe([brut('<ul class="p6-infos__liste" role="list">' + "".join(blocs_infos) + '</ul>'),
                    boutons([("Itinéraire", C.ITINERAIRE, None), ("Appeler le cabinet", C.TEL_URL, "is-style-outline")])], "p6-infos__panneau"),
        ], "p6-infos__cadre"),
    ], "p6-infos dedans", "section", "8. Infos pratiques et accès"))

    m.append(groupe([groupe([p("Questions", "p6-surtitre"), h(C.FAQ_H2),
                    p("Les réponses aux questions les plus fréquentes sur le premier rendez-vous, les soins et les remboursements. Pour toute autre question, le secrétariat se tient à votre disposition."),
                    brut(f'<figure class="p6-faq__photo"><img src="{ph(C.PH["attente"], 900)}" alt="La salle d\'attente du cabinet" loading="lazy"></figure>'),
                    brut(f'<a class="p6-appel" href="{C.TEL_URL}"><span class="p6-appel__ico">{icone("tel", "ico", 20)}</span><span><small>Le secrétariat vous répond</small><strong>{C.TEL}</strong></span></a>')], "p6-faq__tete"), groupe(faq_blocs(), "faq__liste")], "p6-faq faq dedans", "section", "9. Questions fréquentes"))

    m.append(groupe([groupe([groupe([p("Rendez-vous", "p6-surtitre"), h(escape(C.FIN_H2)), p(escape(C.FIN_TXT))], "p6-fin__texte"), btn_rdv_final()], "p6-fin__carte dedans")], "p6-fin", "section", "10. Prendre rendez-vous"))
    return "\n\n".join(m)


PROPOSITIONS = {
    1: {"nom": "Sobre minéral", "page": proposition_1, "bandeau": True, "barre_infos": False},
    2: {"nom": "Nuit", "page": proposition_2, "bandeau": True, "barre_infos": False},
    3: {"nom": "Lagon moderne", "page": proposition_3, "bandeau": True, "barre_infos": False},
    4: {"nom": "Complet et interactif", "page": proposition_4, "bandeau": False, "barre_infos": True},
    5: {"nom": "Clarté", "page": proposition_5, "bandeau": False, "barre_infos": False},
    6: {"nom": "Prestige", "page": proposition_6, "bandeau": False, "barre_infos": True},
    7: {"nom": "Nuit, variante bleu glacier", "page": proposition_2, "bandeau": True, "barre_infos": False, "base": 2},
}


def ecrire(n):
    cfg = PROPOSITIONS[n]
    logo, ico, var = L.LOGOS[n]
    # Logos
    for dossier in (THEME / "assets" / "logos", Path("/mnt/project-files/logos")):
        dossier.mkdir(parents=True, exist_ok=True)
        (dossier / f"logo-{n}.svg").write_text(logo(), encoding="utf-8")
        (dossier / f"logo-{n}-clair.svg").write_text(var["clair"](), encoding="utf-8")
        (dossier / f"icone-{n}.svg").write_text(ico(), encoding="utf-8")
    # Le numéro de téléphone ne se coupe jamais en fin de ligne.
    tel = lambda t: t.replace(C.TEL, C.TEL.replace(" ", "\u00a0"))
    tete = tel(entete(logo(), cfg["bandeau"], cfg["barre_infos"]))
    bas = tel(pied(var["clair"]()) + NOTE_PHOTOS)
    (THEME / "parts").mkdir(exist_ok=True)
    (THEME / "parts" / f"header-{n}.html").write_text(brut(tete) + "\n", encoding="utf-8")
    (THEME / "parts" / f"footer-{n}.html").write_text(brut(bas) + "\n", encoding="utf-8")
    corps = tel(cfg["page"]())
    CONTENU.mkdir(parents=True, exist_ok=True)
    (CONTENU / f"accueil-{n}.html").write_text(corps + "\n", encoding="utf-8")
    # Aperçu local
    a = "../../home/claude/matrismile-wp/theme/matrismile/assets"
    a = str(THEME / "assets")
    b = cfg.get("base", n)
    apercu = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
              f'<title>Proposition {n}</title><link rel="stylesheet" href="file://{a}/css/polices.css">'
              f'<link rel="stylesheet" href="file://{a}/css/base.css"><link rel="stylesheet" href="file://{a}/css/p{b}.css">'
              + (f'<link rel="stylesheet" href="file://{a}/css/p{n}.css">' if b != n else '') + '</head>'
              f'<body class="mx p{b} p{n}"><div class="wp-site-blocks"><header class="wp-block-template-part">{tete}</header>'
              f'<main class="wp-block-post-content">{corps}</main><footer class="wp-block-template-part">{bas}</footer></div>'
              f'<script src="file://{a}/js/base.js"></script></body></html>')
    Path("/tmp/prev").mkdir(exist_ok=True)
    Path(f"/tmp/prev/p{n}.html").write_text(apercu, encoding="utf-8")
    print(f"proposition {n} écrite ({len(corps)} caractères)")


if __name__ == "__main__":
    for n in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else PROPOSITIONS):
        ecrire(n)
