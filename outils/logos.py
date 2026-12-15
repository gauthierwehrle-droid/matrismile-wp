"""Logos des 6 propositions, en SVG vectorisé (texte converti en tracés).

Les tracés des lettres sont calculés depuis les polices du thème (licence OFL),
pour que le logo s'affiche à l'identique partout, sans dépendre d'une police.
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

POLICES = Path(__file__).resolve().parent.parent / "theme" / "matrismile" / "assets" / "fonts"
_cache = {}


def _police(nom):
    if nom not in _cache:
        _cache[nom] = TTFont(POLICES / nom)
    return _cache[nom]


def texte(chaine, police, taille, x=0, y=0, espacement=0.0, ancre="start"):
    """Renvoie (d, largeur) : le tracé SVG du texte, ligne de base en y."""
    f = _police(police)
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    upm = f["head"].unitsPerEm
    k = taille / upm
    noms = [cmap[ord(c)] for c in chaine]
    largeurs = [f["hmtx"][n][0] * k for n in noms]
    total = sum(largeurs) + espacement * (len(chaine) - 1)
    if ancre == "middle":
        x -= total / 2
    elif ancre == "end":
        x -= total
    pen = SVGPathPen(gs)
    cx = x
    for n, l in zip(noms, largeurs):
        tp = TransformPen(pen, (k, 0, 0, -k, cx, y))
        gs[n].draw(tp)
        cx += l + espacement
    return pen.getCommands(), total


def _svg(vb, corps, titre):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{titre}">'
            f"<title>{titre}</title>{corps}</svg>")


# ---------------------------------------------------------------- 1. Sobre minéral

def logo1(encre="#1F2A28", accent="#3E5650"):
    d, w = texte("matrismile", "manrope-latin-600-normal.woff2", 44, 0, 44, espacement=-1.2)
    # Le sourire : un arc fin sous « smile », qui reprend la courbe d'une lèvre.
    d2, w2 = texte("matri", "manrope-latin-600-normal.woff2", 44, 0, 44, espacement=-1.2)
    x0, x1 = w2 + 2, w - 2
    arc = f'<path d="M{x0:.1f} 54 Q{(x0 + x1) / 2:.1f} 66 {x1:.1f} 54" fill="none" stroke="{accent}" stroke-width="3.2" stroke-linecap="round"/>'
    corps = f'<path d="{d}" fill="{encre}"/>{arc}'
    return _svg(f"-2 0 {w + 4:.0f} 70", corps, "Matrismile")


def icone1(fond="#3E5650", encre="#F3EFE8"):
    d, w = texte("m", "manrope-latin-600-normal.woff2", 40, 32, 38, ancre="middle")
    return _svg("0 0 64 64", f'<rect width="64" height="64" rx="14" fill="{fond}"/><path d="{d}" fill="{encre}"/>'
                f'<path d="M20 46 Q32 54 44 46" fill="none" stroke="{encre}" stroke-width="3" stroke-linecap="round"/>', "Matrismile")


# ---------------------------------------------------------------- 2. Nuit

def logo2(encre="#E9E4DA", laiton="#C6A15B", sous_titre=True):
    m, _ = texte("M", "cormorant-garamond-latin-600-normal.woff2", 40, 32, 40, ancre="middle")
    mark = (f'<circle cx="32" cy="32" r="29" fill="none" stroke="{laiton}" stroke-width="1.4"/>'
            f'<path d="{m}" fill="{encre}"/>'
            f'<path d="M22 46 Q32 52 42 46" fill="none" stroke="{laiton}" stroke-width="1.6" stroke-linecap="round"/>')
    mot, wm = texte("MATRISMILE", "cormorant-garamond-latin-600-normal.woff2", 27, 78, 33, espacement=3.2)
    corps = mark + f'<path d="{mot}" fill="{encre}"/>'
    largeur = 78 + wm
    if sous_titre:
        st, ws = texte("CABINET DENTAIRE · SAINT-DENIS", "karla-latin-500-normal.woff2", 7.6, 79, 49, espacement=1.9)
        corps += f'<path d="{st}" fill="{laiton}"/>'
        largeur = max(largeur, 79 + ws)
    return _svg(f"0 0 {largeur + 2:.0f} 64", corps, "Matrismile, cabinet dentaire")


def icone2(fond="#0D1418", laiton="#C6A15B"):
    m, _ = texte("M", "cormorant-garamond-latin-600-normal.woff2", 40, 32, 40, ancre="middle")
    return _svg("0 0 64 64", f'<rect width="64" height="64" fill="{fond}"/><circle cx="32" cy="32" r="27" fill="none" stroke="{laiton}" stroke-width="1.6"/>'
                f'<path d="{m}" fill="#E9E4DA"/><path d="M22 46 Q32 52 42 46" fill="none" stroke="{laiton}" stroke-width="1.8" stroke-linecap="round"/>', "Matrismile")


# ---------------------------------------------------------------- 3. Lagon

DENT = ("M12 5.2C10.8 4.3 9.6 3.6 7.8 3.6C5.2 3.6 3.8 5.6 4 8.2C4.2 10.6 5.2 11.8 5.7 13.8C6.2 15.8 6.4 18.4 7.2 20"
        "C7.7 21 8.8 20.9 9.1 19.8C9.6 17.9 10 15.2 12 15.2C14 15.2 14.4 17.9 14.9 19.8C15.2 20.9 16.3 21 16.8 20"
        "C17.6 18.4 17.8 15.8 18.3 13.8C18.8 11.8 19.8 10.6 20 8.2C20.2 5.6 18.8 3.6 16.2 3.6C14.4 3.6 13.2 4.3 12 5.2Z")


def marque3(sarcelle="#1D4E89", corail="#4F9BF0", creme="#FFFFFF"):
    return (f'<rect width="48" height="48" rx="13" fill="{sarcelle}"/>'
            f'<g transform="translate(6 5) scale(1.5)"><path d="{DENT}" fill="{creme}"/>'
            f'<path d="M8.2 9.6Q12 12.6 15.8 9.6" fill="none" stroke="{corail}" stroke-width="1.5" stroke-linecap="round"/></g>')


def logo3(encre="#0F1B2D", **kw):
    mot, w = texte("matrismile", "bricolage-grotesque-latin-700-normal.woff2", 34, 60, 35, espacement=-0.6)
    return _svg(f"0 0 {62 + w:.0f} 48", marque3(**kw) + f'<path d="{mot}" fill="{encre}"/>', "Matrismile")


def icone3():
    return _svg("0 0 48 48", marque3(), "Matrismile")


# ---------------------------------------------------------------- 4. Complet (bleu)

def marque4(argile="#0B7FB8", sable="#BFE3F2"):
    # Un disque clair, une dent stylisée en demi-lune et un sourire.
    return (f'<circle cx="26" cy="27" r="22" fill="{sable}"/>'
            f'<path d="M14 27a12 12 0 0 1 24 0Z" fill="{argile}"/>'
            f'<path d="M8 31Q26 44 44 31" fill="none" stroke="{argile}" stroke-width="3.6" stroke-linecap="round"/>')


def logo4(encre="#0E1E2E", argile="#0B7FB8", sous_titre=True, marque=None):
    mot, w = texte("Matrismile", "sora-latin-600-normal.woff2", 28, 60, 30, espacement=-0.5)
    corps = (marque or marque4()) + f'<path d="{mot}" fill="{encre}"/>'
    if sous_titre:
        st, ws = texte("cabinet dentaire · Saint-Denis", "source-sans-3-latin-600-normal.woff2", 11.5, 61, 46, espacement=0.3)
        corps += f'<path d="{st}" fill="{argile}"/>'
        w = max(w, ws)
    return _svg(f"0 0 {64 + w:.0f} 54", corps, "Matrismile, cabinet dentaire")


def icone4():
    return _svg("0 0 52 52", f'<rect width="52" height="52" rx="12" fill="#F4F8FB"/>' + marque4(), "Matrismile")



# ---------------------------------------------------------------- 5. Clarté

def marque5(fond="#0C2D57", dent="#FFFFFF", eclat="#6FB3F0"):
    # Une dent pleine dans un disque, et un éclat : la propreté, la lumière.
    return (f'<circle cx="24" cy="24" r="24" fill="{fond}"/>'
            f'<g transform="translate(9.6 9.2) scale(1.2)"><path d="{DENT}" fill="{dent}"/></g>'
            f'<path d="M37.5 6.5l1.4 3.6 3.6 1.4-3.6 1.4-1.4 3.6-1.4-3.6-3.6-1.4 3.6-1.4Z" fill="{eclat}"/>')


def logo5(encre="#0C2D57", accent="#2A7BD3", marque=None):
    mot1, w1 = texte("Matri", "plus-jakarta-sans-latin-700-normal.woff2", 30, 60, 33, espacement=-0.6)
    mot2, w2 = texte("smile", "plus-jakarta-sans-latin-700-normal.woff2", 30, 60 + w1 - 0.6, 33, espacement=-0.6)
    corps = (marque or marque5()) + f'<path d="{mot1}" fill="{encre}"/><path d="{mot2}" fill="{accent}"/>'
    return _svg(f"0 0 {62 + w1 + w2:.0f} 48", corps, "Matrismile")


def icone5():
    return _svg("0 0 48 48", marque5(), "Matrismile")


# ---------------------------------------------------------------- 6. Prestige

def logo6(encre="#0A1F3C", accent="#2F6DB5", fin="#8A9BB3"):
    mot, w = texte("Matrismile", "fraunces-latin-500-normal.woff2", 38, 0, 36, espacement=-0.4)
    debut, wd = texte("Matri", "fraunces-latin-500-normal.woff2", 38, 0, 36, espacement=-0.4)
    x0, x1 = wd + 3, w - 4
    arc = f'<path d="M{x0:.1f} 44 Q{(x0 + x1) / 2:.1f} 52 {x1:.1f} 44" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round"/>'
    st, ws = texte("CABINET DENTAIRE", "plus-jakarta-sans-latin-600-normal.woff2", 8.2, w / 2, 64, espacement=2.6, ancre="middle")
    corps = f'<path d="{mot}" fill="{encre}"/>{arc}<path d="{st}" fill="{fin}"/>'
    return _svg(f"-2 0 {w + 4:.0f} 68", corps, "Matrismile, cabinet dentaire")


def icone6(fond="#0A1F3C", encre="#FFFFFF", accent="#6FA3E0"):
    m, _ = texte("m", "fraunces-latin-500-normal.woff2", 40, 32, 36, ancre="middle")
    return _svg("0 0 64 64", f'<rect width="64" height="64" rx="16" fill="{fond}"/><path d="{m}" fill="{encre}"/>'
                f'<path d="M21 45 Q32 52 43 45" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round"/>', "Matrismile")

LOGOS = {
    1: (logo1, icone1, {"clair": lambda: logo1("#F3EFE8", "#B9CBC6")}),
    2: (logo2, icone2, {"clair": lambda: logo2()}),
    3: (logo3, icone3, {"clair": lambda: logo3("#F5F9FD", sarcelle="#2A6FD6")}),
    4: (logo4, icone4, {"clair": lambda: logo4("#F4F8FB", "#BFE3F2", marque=marque4("#0B7FB8", "#E4F2F9"))}),
    5: (logo5, icone5, {"clair": lambda: logo5("#FFFFFF", "#8CC4F5", marque=marque5("#FFFFFF", "#0C2D57", "#2A7BD3"))}),
    7: (lambda: logo2(laiton="#7CC4F0"), lambda: icone2(laiton="#7CC4F0"), {"clair": lambda: logo2(laiton="#7CC4F0")}),
    6: (logo6, icone6, {"clair": lambda: logo6("#FFFFFF", "#8CB8EC", "#9FB1C9")}),
}
