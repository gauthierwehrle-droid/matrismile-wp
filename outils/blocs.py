"""Petits constructeurs de blocs WordPress (sérialisation identique à celle de l'éditeur)."""
import html as _html
import json


def _attrs(attrs):
    if not attrs:
        return ""
    s = json.dumps(attrs, ensure_ascii=False, separators=(",", ":"))
    s = s.replace("--", "\\u002d\\u002d").replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return " " + s


def bloc(nom, attrs=None, interieur=None):
    a = _attrs(attrs)
    if interieur is None:
        return f"<!-- wp:{nom}{a} /-->"
    return f"<!-- wp:{nom}{a} -->\n{interieur}\n<!-- /wp:{nom} -->"


def esc(s):
    return _html.escape(s, quote=False)


def cls(*noms):
    return " ".join(n for n in noms if n)


def groupe(enfants, classe=None, tag="div", nom=None, ancre=None):
    a = {}
    if nom:
        a["metadata"] = {"name": nom}
    if ancre:
        a["anchor"] = ancre
    if tag != "div":
        a["tagName"] = tag
    if classe:
        a["className"] = classe
    a["layout"] = {"type": "default"}
    idattr = f'id="{ancre}" ' if ancre else ""
    corps = "\n\n".join(e for e in enfants if e)
    return bloc("group", a, f'<{tag} {idattr}class="{cls("wp-block-group", classe)}">{corps}</{tag}>')


def p(contenu_html, classe=None):
    a = {"className": classe} if classe else {}
    c = f' class="{classe}"' if classe else ""
    return bloc("paragraph", a, f"<p{c}>{contenu_html}</p>")


def h(contenu_html, niveau=2, classe=None):
    a = {}
    if niveau != 2:
        a["level"] = niveau
    if classe:
        a["className"] = classe
    return bloc("heading", a, f'<h{niveau} class="{cls("wp-block-heading", classe)}">{contenu_html}</h{niveau}>')


def bouton(label, url, style=None):
    a = {"className": style} if style else {}
    return bloc("button", a, f'<div class="{cls("wp-block-button", style)}"><a class="wp-block-button__link wp-element-button" href="{_html.escape(url)}">{label}</a></div>')


def boutons(liste, classe=None):
    """liste de (label, url, style)"""
    a = {"className": classe} if classe else {}
    inner = "\n\n".join(bouton(*b) for b in liste)
    return bloc("buttons", a, f'<div class="{cls("wp-block-buttons", classe)}">{inner}</div>')


def image(url, alt, classe=None):
    a = {"sizeSlug": "large", "linkDestination": "none"}
    if classe:
        a["className"] = classe
    return bloc("image", a, f'<figure class="{cls("wp-block-image size-large", classe)}"><img src="{_html.escape(url)}" alt="{_html.escape(alt)}"/></figure>')


def liste(items_html, classe=None, ordonnee=False):
    a = {}
    if ordonnee:
        a["ordered"] = True
    if classe:
        a["className"] = classe
    tag = "ol" if ordonnee else "ul"
    li = "\n\n".join(bloc("list-item", None, f"<li>{i}</li>") for i in items_html)
    return bloc("list", a, f'<{tag} class="{cls("wp-block-list", classe)}">{li}</{tag}>')


def details(question, reponse_html, classe=None):
    a = {"className": classe} if classe else {}
    return bloc("details", a, f'<details class="{cls("wp-block-details", classe)}"><summary>{question}</summary>{p(reponse_html)}</details>')


def brut(code):
    """Bloc HTML personnalisé (SVG, éléments décoratifs)."""
    return bloc("html", None, code)


def partie(slug, tag=None):
    a = {"slug": slug}
    if tag:
        a["tagName"] = tag
    return bloc("template-part", a)
