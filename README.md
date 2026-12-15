# Matrismile : site WordPress

Thème WordPress sur mesure du cabinet dentaire Matrismile (Saint-Denis, La Réunion), réalisé par Reuniweb Marketing.

## Propositions de page d'accueil (WordPress Playground)

| Proposition | Lien de démonstration |
|---|---|
| 1. Sobre minéral | https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/gauthierwehrle-droid/matrismile-wp/main/blueprints/proposition-1.json |
| 2. Nuit | https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/gauthierwehrle-droid/matrismile-wp/main/blueprints/proposition-2.json |
| 3. Lagon moderne | https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/gauthierwehrle-droid/matrismile-wp/main/blueprints/proposition-3.json |
| 4. Complet et interactif | https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/gauthierwehrle-droid/matrismile-wp/main/blueprints/proposition-4.json |

Chaque lien installe WordPress dans le navigateur du visiteur, avec le thème et la page d'accueil de la proposition. Rien n'est publié ni indexé ; les modifications faites dans l'administration ne sont pas conservées.

## Organisation

- `theme/matrismile/` : thème bloc (en-têtes, pieds de page, styles et scripts des 4 propositions, polices auto-hébergées, logos).
- `plugin/matrismile-demo/` : crée la page d'accueil choisie et les pages du menu pour la démonstration.
- `blueprints/` : un blueprint Playground par proposition.
- `outils/accueils.py` : génère en-têtes, pieds de page, contenus et logos à partir des textes validés (`outils/contenu.py`, repris du fichier « Structure et textes du site »).
- `.claude/skills/impeccable/` : skill de design Impeccable, version Markdown seule (voir `PROVENANCE.md`).

Photos : images d'illustration Unsplash (licence libre), à remplacer par celles du cabinet.
