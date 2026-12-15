# Provenance du skill Impeccable

- Source : https://github.com/pbakaus/impeccable (dossier `.claude/skills/impeccable/`)
- Commit épinglé : `fb9c4bb1b0810391c8a937fab17aa7a6de3215e9` (15/12/2026), skill version 4.13.16
- Licence : Apache 2.0 (fichier LICENSE ci-joint)
- Ajouté le 15/12/2026 à la demande de Gauthier Wehrle (Reuniweb Marketing).

## Modifications par rapport à l'original

Seuls `SKILL.md` et les fichiers Markdown de `reference/` ont été repris. Ont été retirés :

- `scripts/` en entier : le lanceur shell `impeccable` (et `impeccable.cmd`) exécute un binaire qu'il télécharge depuis internet, plus des scripts JavaScript du mode « live » et des données de polices.
- `reference/hooks.md`, `doctor.md`, `live.md`, `live-setup.md`, `generate.md` : ils servent uniquement à piloter ce binaire (installation de hooks, serveur local, modification de configuration).
- Les agents, hooks et réglages (`.claude/agents/`, `.claude/settings.json`, `.agents/hooks.json`) du dépôt d'origine.

`SKILL.md` porte en tête une note qui interdit de réinstaller le moteur, et les lignes `live`, `generate` et les utilitaires ont été retirées de son tableau.

## Contrôles effectués

- Aucun fichier exécutable, binaire ou script dans ce dossier (Markdown uniquement, plus LICENSE).
- Recherche dans tous les fichiers : pas d'appel réseau à exécuter (seules URL : documentation impeccable.style, spécification design.md, exemples localhost du mode live retiré), pas de commande d'installation hors fichiers retirés, pas d'accès aux secrets, à `~/.ssh` ou aux variables d'environnement, pas de caractères invisibles ni de consignes cachées.
- Pour mettre à jour : reprendre la même procédure sur un nouveau commit et refaire ces contrôles.
