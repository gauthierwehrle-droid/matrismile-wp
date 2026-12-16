"""Éléments partagés par les 6 propositions : icônes, en-tête (menu réel), pied de page."""
from html import escape

import contenu as C

# ---------------------------------------------------------------- icônes (trait 1,5, dessinées à la main)

DENT = ("M12 5.2C10.8 4.3 9.6 3.6 7.8 3.6C5.2 3.6 3.8 5.6 4 8.2C4.2 10.6 5.2 11.8 5.7 13.8C6.2 15.8 6.4 18.4 7.2 20"
        "C7.7 21 8.8 20.9 9.1 19.8C9.6 17.9 10 15.2 12 15.2C14 15.2 14.4 17.9 14.9 19.8C15.2 20.9 16.3 21 16.8 20"
        "C17.6 18.4 17.8 15.8 18.3 13.8C18.8 11.8 19.8 10.6 20 8.2C20.2 5.6 18.8 3.6 16.2 3.6C14.4 3.6 13.2 4.3 12 5.2Z")

_TRACES = {
    "esthetique": f'<path d="{DENT}"/><path d="M19.6 1.6v3.6M17.8 3.4h3.6"/><path d="M8.6 7.4c.8-.9 1.8-1.2 2.8-.9"/>',
    "prothese-fixe": '<path d="M4 9.2C4 5.7 5.6 3.6 8 3.6c1.8 0 2.8.8 4 1.6 1.2-.8 2.2-1.6 4-1.6 2.4 0 4 2.1 4 5.6V11H4Z"/><path d="M7 11l1.2 9.4h7.6L17 11"/>',
    "prothese-amovible": '<path d="M3 17C3 9.8 7.2 5.2 12 5.2S21 9.8 21 17h-3.6c0-5-2.4-8.2-5.4-8.2S6.6 12 6.6 17Z"/><path d="M9 8.6v1.8M12 8v1.8M15 8.6v1.8"/>',
    "implant": '<path d="M6.2 7.2c0-2.3 1.2-3.7 3-3.7 1.2 0 2 .6 2.8 1.2.8-.6 1.6-1.2 2.8-1.2 1.8 0 3 1.4 3 3.7v2.4H6.2Z"/><path d="M10.4 9.6v2h3.2v-2"/><path d="M10.6 11.6l.5 9h1.8l.5-9M9.6 14h4.8M9.9 16.4h4.2M10.3 18.8h3.4"/>',
    "gencive": f'<path d="{DENT}"/><path d="M2.6 12.6c2.4-1.4 4.4.8 6.4-.4s3-1.6 6-.2 3.8.4 6.4-.6"/>',
    "canal": f'<path d="{DENT}"/><path d="M10 8.4c0 3-.5 6-1 9.2M14 8.4c0 3 .5 6 1 9.2"/>',
    "tel": '<path d="M5 3.5h3.2l1.6 4.2-2.1 1.4a11 11 0 0 0 5.2 5.2l1.4-2.1 4.2 1.6v3.2a2 2 0 0 1-2.2 2A15.8 15.8 0 0 1 3 5.7a2 2 0 0 1 2-2.2Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5 12 13l8.5-6.5"/>',
    "horloge": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "lieu": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.3"/>',
    "fleche": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "copier": '<rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5V6.5a2 2 0 0 0-2-2h-7a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h2"/>',
    "chevron": '<path d="M6 9l6 6 6-6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "camera": '<rect x="3" y="7" width="18" height="12" rx="2.5"/><circle cx="12" cy="13" r="3.4"/><path d="M8.5 7l1.3-2.5h4.4L15.5 7"/>',
    "ecran": '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8.5 20h7M12 16.5V20"/><path d="M8 12.6c1.4-3.4 2.6-3.4 4 0s2.6 3.4 4 0"/>',
    "usinage": '<path d="M4 20h16M6.5 20V9.5h11V20"/><path d="M9.5 9.5V5h5v4.5M12 13v3"/>',
    "pose": f'<path d="{DENT}"/><path d="M9 9.6l2 2 4-4"/>',
    "urgence": '<path d="M12 3.5 21 19.5H3Z"/><path d="M12 10v4M12 16.8v.1"/>',
    "burger": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "fermer": '<path d="M6 6l12 12M18 6 6 18"/>',
}


def icone(nom, classe="ico", taille=24):
    return (f'<svg class="{classe}" width="{taille}" height="{taille}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_TRACES[nom]}</svg>')


# ---------------------------------------------------------------- en-tête

def entete(logo_svg, bandeau=True, barre_infos=False):
    items = []
    for i, (label, url, sous) in enumerate(C.MENU):
        if sous:
            lis = "".join(f'<li><a href="{u}">{escape(l)}</a></li>' for l, u in sous)
            items.append(
                f'<li class="menu__item menu__item--parent"><a href="{url}" class="menu__lien">{escape(label)}</a>'
                f'<button class="menu__deplier" aria-expanded="false" aria-controls="sous-menu-{i}" aria-label="Afficher le sous-menu {escape(label)}">{icone("chevron", "ico ico--petit", 16)}</button>'
                f'<ul class="menu__sous" id="sous-menu-{i}">{lis}</ul></li>')
        else:
            items.append(f'<li class="menu__item"><a href="{url}" class="menu__lien">{escape(label)}</a></li>')
    haut = ""
    if bandeau:
        haut += (f'<div class="bandeau-info" data-bandeau><p>{escape(C.BANDEAU)}</p>'
                 f'<button class="bandeau-info__fermer" aria-label="Fermer l\'information">{icone("fermer", "ico ico--petit", 16)}</button></div>')
    if barre_infos:
        haut += (f'<div class="barre-infos"><div class="barre-infos__dedans">'
                 f'<span>{icone("horloge", "ico ico--petit", 16)} Du lundi au vendredi, 8 h – 17 h 30</span>'
                 f'<span>{icone("lieu", "ico ico--petit", 16)} 23 rue Félix Guyon, Saint-Denis</span>'
                 f'<a href="/urgences-dentaires/">{icone("urgence", "ico ico--petit", 16)} Urgences dentaires</a>'
                 f'<a href="{C.MAIL_URL}">{icone("mail", "ico ico--petit", 16)} {C.MAIL}</a></div></div>')
    return (
        f'<div class="entete" data-entete>{haut}'
        f'<div class="entete__barre">'
        f'<a class="entete__logo" href="/" aria-label="Matrismile, accueil">{logo_svg}</a>'
        f'<nav class="menu" aria-label="Menu principal" data-menu><ul class="menu__liste">{"".join(items)}</ul>'
        f'<div class="menu__mobile-actions"><a class="btn btn--primaire" href="/nouveaux-patients/">Prendre rendez-vous</a>'
        f'<a class="btn btn--secondaire" href="{C.TEL_URL}">{icone("tel", "ico ico--petit", 18)} {C.TEL}</a></div></nav>'
        f'<div class="entete__actions">'
        f'<a class="entete__tel" href="{C.TEL_URL}" aria-label="Appeler le cabinet au {C.TEL}">{icone("tel", "ico", 20)}<span>{C.TEL}</span></a>'
        f'<a class="btn btn--primaire entete__rdv" href="/nouveaux-patients/">Prendre rendez-vous</a>'
        f'<button class="entete__burger" aria-expanded="false" aria-label="Ouvrir le menu" data-burger>{icone("burger", "ico", 24)}</button>'
        f'</div></div></div>'
    )


def pied(logo_clair, colonnes_extra="", haut=""):
    soins = "".join(f'<li><a href="{u}">{escape(n)}</a></li>' for n, _, u, _ in C.SOINS)
    return (
        f'<div class="pied">{haut}<div class="pied__dedans">'
        f'<div class="pied__col pied__col--marque"><a href="/" class="pied__logo" aria-label="Matrismile, accueil">{logo_clair}</a>'
        f'<p>{escape(C.SIGNATURE)}</p></div>'
        f'<div class="pied__col"><h2 class="pied__titre">Coordonnées</h2><p>23 rue Félix Guyon<br>97400 Saint-Denis, La Réunion<br>'
        f'<a href="{C.TEL_URL}">{C.TEL}</a><br><a href="{C.MAIL_URL}">{C.MAIL}</a></p></div>'
        f'<div class="pied__col"><h2 class="pied__titre">Horaires</h2><p>Du lundi au vendredi<br>de 8 h à 17 h 30</p>'
        f'<p class="pied__note">Samedi, dimanche et jours fériés : fermé</p></div>'
        f'<div class="pied__col"><h2 class="pied__titre">Liens utiles</h2><ul>'
        f'<li><a href="/soins/">Soins</a></li><li><a href="/equipe/">Équipe</a></li>'
        f'<li><a href="/nouveaux-patients/#honoraires">Honoraires</a></li><li><a href="/contact/">Contact</a></li></ul></div>'
        f'{colonnes_extra}</div>'
        f'<div class="pied__bas"><a href="/mentions-legales/">Mentions légales</a><a href="/confidentialite/">Politique de confidentialité</a>'
        f'<span>© Cabinet dentaire Matrismile</span></div></div>'
    )


def initiales(nom):
    mots = [m for m in nom.replace("Dr ", "").split() if m[0].isupper()]
    return "".join(m[0] for m in mots[-2:]) if mots else "?"
