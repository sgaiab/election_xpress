# election_xpress

**Analyse sémantique des présidentielles françaises 2017, 2022 et 2027, sur X et dans la presse.**

[![Tests](https://github.com/sgaiab/election_xpress/actions/workflows/tests.yml/badge.svg)](https://github.com/sgaiab/election_xpress/actions/workflows/tests.yml)
[![Sécurité](https://github.com/sgaiab/election_xpress/actions/workflows/securite.yml/badge.svg)](https://github.com/sgaiab/election_xpress/actions/workflows/securite.yml)
[![Code : MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Textes : CC BY 4.0](https://img.shields.io/badge/textes-CC%20BY%204.0-lightgrey.svg)](LICENSE-docs)

## En deux mots

Ce projet étudie **les mots de la campagne présidentielle** et la façon dont ils évoluent d'une élection à l'autre : les thèmes abordés, le ton, la forme des arguments, les mots propres à chaque période, les idées qui flambent puis disparaissent, et qui impose les sujets (responsables politiques, presse ou public).

**Ce qu'il ne fait pas :**
- aucune prédiction de résultat ;
- aucun candidat favorisé ou visé : tous sont traités avec exactement les mêmes règles, et les résultats par candidat sont publiés pour tous en même temps, dans le même format ;
- les posts sont rattachés aux candidats par leurs hashtags ; les personnes qui postent ne sont jamais classées par camp ;
- aucun profilage : aucun particulier n'est nommé, les résultats publiés sont des agrégats ;
- rien n'est publié pendant la période de réserve électorale.

**Comment on peut le vérifier :** toutes les règles (thèmes, mots, seuils) sont écrites, datées et verrouillées par une empreinte numérique **avant** la collecte des données. L'historique de ce dépôt en garde la trace, et le [dossier d'audit](audit/README.md) consigne chaque version, chaque collecte et chaque erreur corrigée.

📄 **Pour comprendre la méthode :** [le cadrage complet](docs/cadrage.md).

📰 **Les articles publiés sur X :** [archive datée](articles/README.md), chaque correction visible dans l'historique.

## Où en est le projet

> **En phase de conception** : tout peut encore changer du jour au lendemain. Seules les versions « figées » du protocole, une fois gelées et leur empreinte publiée, engagent le projet.

### Feuille de route

| Version | Périmètre | Nature |
|---|---|---|
| **V0.1** | Presse | conception et essai exploratoire sur 2017 |
| **V0.1-collecte** | Presse, RSS 2027 | **figée** : règles de collecte seules, avant le 03/01/2027 |
| **V0.2** | Presse | **figée** : protocole d'analyse presse gelé, empreinte publiée |
| **V0.3** | Presse + X | conception du volet X, après un test de l'API |
| **V0.4** | Presse + X | **figée** |
| **V0.5** | Presse + X + YouTube | conception du volet YouTube (API officielle) |
| **Valpha** | Presse + X + YouTube | **figée** : première version complète |

Ordre changé le 17/12/2026 : le projet commence par **la presse, parce qu'elle est accessible gratuitement**. Les archives de GDELT sont publiques, sans compte ni paiement, et celles de 2017 sont déjà collectées. **L'API de X, elle, est payante dès la première requête** (paiement à l'usage) : on ne l'ouvrira qu'après un test court et plafonné. Détails dans le cadrage, section 13.

Une version « figée » est gelée **avant** la collecte qu'elle encadre ; toute modification ultérieure donne une nouvelle version. Version en cours : **V0.1**.

| Étape | État |
|---|---|
| Cadrage (thèmes, ton, forme de l'argument, idées et comptes météores, audit) | brouillon (V0.1) |
| Moteur d'analyse (presse, déclarations publiques, idées météores) | écrit et testé sur données fictives |
| Collecte presse GDELT | écrite ; F1 2017 collectée (essai exploratoire) |
| Collecte RSS 2027 | en rodage depuis le 17/12/2026 ; règles de collecte à figer avant le 03/01/2027 |
| Consultations Wikipédia | collecte écrite ; 2017 et 2022 en cours |
| Module X | à écrire (V0.3), après le test de l'API |
| Article de méthode | à la publication de V0.2, avec l'empreinte du protocole |
| Premiers résultats | 2017 et 2022 d'abord, puis 2027 |

## Sources

| Module | Données | Ce qui est stocké |
|---|---|---|
| `sources/gdelt.py`, `collecte_gdelt.py` | fichiers bruts GDELT GKG 2.1 (2017, 2022, 2027), articles en français | lien, média, date, titre tiré de l'adresse, thèmes et ton GDELT, comptages de mots par dictionnaire calculés par GDELT sur le texte entier ; jamais le texte de l'article |
| `sources/rss.py`, `collecte_rss.py` | 43 flux RSS de 33 médias, plus les plans de site « Google Actualités » de RTL et La Provence (2027), interrogés toutes les 10 minutes depuis le VPS ; sites des candidats et partis (34 sources, usage descriptif) | titre, résumé tronqué, date, lien |
| `collecte_wikipedia.py` | consultations quotidiennes des pages Wikipédia en français (API officielle de Wikimedia) : candidats, partis, thèmes, élection | nombre de consultations par jour et par page, renvois compris |
| `sources/statements.py` | débats, programmes, discours publics | texte intégral des déclarations publiques ; titres pour vie-publique |
| `sources/x_posts.py` | à venir | identifiant de compte remplacé par une empreinte à clé secrète |

Europresse sert uniquement à vérifier un échantillon à la main : la fouille automatique y est interdite. Les temps de parole de l'Arcom servent de contrôle, en dehors de cette base.

## Ce que ce dépôt ne contient pas

Aucune donnée collectée, aucune base, aucune clé (voir [`.gitignore`](.gitignore)). Les données brutes ne sont pas publiées, conformément aux conditions des plateformes et à la protection des personnes.

**Règle de sécurité des envois.** Un contrôle automatique ([`.githooks/verifier.sh`](.githooks/verifier.sh)) s'exécute avant chaque enregistrement et avant chaque envoi, puis à nouveau sur GitHub :
- **liste blanche** : seuls les fichiers aux emplacements prévus (code, tests, configuration, docs, audit, articles) sont acceptés ;
- **taille** : aucun fichier de plus de 1 Mo ;
- **contenu** : aucune adresse e-mail, aucune adresse IP, aucun jeton ni clé secrète ;
- **auteur** : chaque commit est signé avec une adresse masquée.

Pour l'activer après avoir copié le dépôt : `git config core.hooksPath .githooks`.

## Utilisation (partie technique)

Python 3.10 ou plus récent, bibliothèque standard seulement : rien à installer. Une seule commande accède au réseau : la collecte GDELT (`python -m electionxpress.collecte_gdelt`), gratuite, sans clé ni compte ; toutes les autres travaillent hors ligne.

```
python -m electionxpress fenetres                       # dates des fenêtres d'analyse
python -m electionxpress figer --raison "..."           # fige la configuration (copie + empreinte SHA-256)
python -m electionxpress ingerer gdelt donnees/gdelt/*.zip
python -m electionxpress ingerer rss donnees/rss/*.xml
python -m electionxpress classer                        # classement témoin par lexique
python -m electionxpress meteores --election 2017       # idées météores
python -m electionxpress empreinte                      # empreinte de la configuration actuelle
```

Tout classement porte l'empreinte de la configuration qui l'a produit. Si la configuration change, il faut figer une nouvelle version ; les anciens classements restent comparables à leur version.

Tests (données fictives seulement) :
```
python -m unittest discover -s tests -t . -v
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| [`docs/`](docs/cadrage.md) | Le cadrage : règles, mesures, garde-fous |
| [`audit/`](audit/README.md) | Le dossier d'audit : versions, collectes, décisions de l'IA, erreurs, RGPD, publications |
| [`articles/`](articles/README.md) | Les articles publiés sur X, datés |
| `config/` | Listes et paramètres (thèmes, lexiques, fenêtres, météores), figés avant usage |
| `electionxpress/` | Le moteur d'analyse (Python) |
| `tests/` | Les tests, sur données fictives |

## Participer

Les remarques sur la **méthode** et le **code** sont bienvenues : voir [CONTRIBUTING.md](CONTRIBUTING.md). Ce dépôt n'est pas un lieu de débat politique.

## Citer ce projet

Voir [CITATION.cff](CITATION.cff) (bouton « Cite this repository » de GitHub).

## Licences

- Code : [MIT](LICENSE).
- Textes de méthode (`docs/`, `audit/`, `articles/`) : [CC BY 4.0](LICENSE-docs), réutilisation libre en citant la source.

## Reste à faire

- Vérifier les noms de champs du fichier vie-publique (`config/sources.json`) sur le vrai fichier.
- Script de téléchargement GDELT ciblé (jours des fenêtres seulement, fichiers traduits inclus).
- Collecte RSS 2027 à partir de fin décembre 2026.
- Classement par IA (émotion, agressivité, forme de l'argument, position par candidat), dans le budget de 100 € par mois au maximum, toutes dépenses comprises.
- Calibrer les seuils des météores sur 2017, puis figer.
