# election_xpress : analyse sémantique des présidentielles (2017, 2022, 2027), sur X et dans la presse

Décrit l'évolution des mots de la campagne (thèmes, ton, forme de l'argument, mots distinctifs, idées météores,
qui fixe l'agenda). Ne prédit aucun résultat. Les candidats sont toujours traités comme un seul
groupe, avec des règles identiques pour chacun. Le cadrage est dans `docs\cadrage.md`.

Python 3 standard seulement : rien à installer. Aucune commande ne fait d'appel réseau, payant ou non.

## Sources (phase 1, retenues le 07/12/2026)
| Module | Données | Ce qui est stocké |
|---|---|---|
| `sources/gdelt.py` | fichiers bruts GDELT GKG 2.1 (2017, 2022, 2027) | lien, média, date, titre, thèmes et ton GDELT ; jamais le texte de l'article |
| `sources/rss.py` | flux RSS/Atom enregistrés (2027) | titre, résumé tronqué, date, lien |
| `sources/statements.py` | débats, programmes (JSONL tenu à la main), discours vie-publique | texte intégral des déclarations publiques ; titres pour vie-publique |
| `sources/x_posts.py` | plus tard | — |

Europresse sert uniquement à vérifier un échantillon à la main : la fouille automatique y est interdite.
Les temps de parole Arcom servent de contrôle, en dehors de cette base.

## Mode d'emploi (dans PowerShell, depuis ce dossier)
1. Relire et valider les listes de `config\` (thèmes, lexiques, masquage, paramètres des météores).
2. Figer : `python -m electionxpress figer --raison "première version validée"`.
   Une copie horodatée et son empreinte SHA-256 sont écrites dans `config\frozen\`. Tout classement
   porte l'empreinte de la configuration qui l'a produit ; si la configuration change, il faut
   figer une nouvelle version, et les anciens classements restent comparables à leur version.
3. Ingérer les fichiers téléchargés : `python -m electionxpress ingerer gdelt donnees\gdelt\*.zip` (idem `rss`, `declarations`, `vie-publique --election 2022`).
4. Classer (témoin par lexique) : `python -m electionxpress classer`.
5. Idées météores : `python -m electionxpress meteores --election 2017`.

Autres commandes : `fenetres` (dates F1/F2/F3), `empreinte` (SHA-256 de la configuration actuelle).

## Dossier d'audit
`audit\` : tenu dès le début, avant la première collecte (versions du protocole, journal des collectes, décisions de l'IA, validation manuelle, neutralité, erreurs, registre RGPD, publications). Voir `audit\README.md`.

## Tests
`python -m unittest discover -s tests -t . -v` : 24 tests, données fictives seulement.

## Ce que ce dépôt ne contient pas
Aucune donnée collectée, aucune base, aucune clé : voir `.gitignore`. Les résultats publiés ne donnent que des agrégats, et aucun particulier n'est nommé.

## Licences
- Code : MIT (`LICENSE`).
- Textes de méthode (`docs\`, `audit\`) : CC BY 4.0 (réutilisation libre en citant la source).

## Reste à faire
- Vérifier les noms de champs du fichier vie-publique (`config\sources.json`) sur le vrai fichier.
- Script de téléchargement GDELT ciblé (jours des fenêtres seulement, fichiers traduits inclus).
- Collecte RSS 2027 à partir de fin décembre 2026.
- Classement par IA (émotion, agressivité, forme de l'argument) : seulement avec accord explicite, budget 200 € au total.
- Calibrer les seuils des météores sur 2017, puis figer.
