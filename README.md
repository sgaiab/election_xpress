# election_xpress

**Analyse sémantique des présidentielles françaises 2017, 2022 et 2027 : presse, sites des candidats et des partis, consultations Wikipédia ; X à venir.**

[![Tests](https://github.com/sgaiab/election_xpress/actions/workflows/tests.yml/badge.svg)](https://github.com/sgaiab/election_xpress/actions/workflows/tests.yml)
[![Sécurité](https://github.com/sgaiab/election_xpress/actions/workflows/securite.yml/badge.svg)](https://github.com/sgaiab/election_xpress/actions/workflows/securite.yml)
[![Code : MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Textes : CC BY 4.0](https://img.shields.io/badge/textes-CC%20BY%204.0-lightgrey.svg)](LICENSE-docs)

> 🇬🇧 **In English** — [summary below](#in-english).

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

⚖️ **Sur quoi reposent les listes de candidats et de soutiens :** la [hiérarchie des sources](docs/hierarchie_sources.md) et le [registre des preuves](docs/registre_preuves.md), ouverts à la critique.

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

Ordre changé le 17/12/2026 : le projet commence par **la presse, parce qu'elle est accessible gratuitement**. Les archives de GDELT sont publiques, sans compte ni paiement, et celles de 2017 et 2022 sont déjà collectées. **L'API de X, elle, est payante dès la première requête** (paiement à l'usage) : on ne l'ouvrira qu'après un test court et plafonné. Détails dans le cadrage, section 13.

Une version « figée » est gelée **avant** la collecte qu'elle encadre ; toute modification ultérieure donne une nouvelle version. Version en cours : **V0.1**.

| Étape | État |
|---|---|
| Cadrage (thèmes, ton, forme de l'argument, idées et comptes météores, audit) | brouillon (V0.1) |
| Moteur d'analyse (presse, déclarations publiques, idées météores) | écrit ; tests automatiques sur données fictives, collectes réelles en cours (lignes suivantes) ; aucune analyse avant le gel du protocole |
| Collecte presse GDELT | 2017 et 2022 collectés en entier (trois fenêtres chacune) : 22 421 fichiers lus (266 Go), **4 215 038 articles en français** gardés (2017 : 2 902 787 ; 2022 : 1 312 251) ; fin de campagne 2017 incomplète chez GDELT (environ 10 % des quarts d'heure absents) ; 2027 à collecter au fil de la campagne |
| Collecte presse RSS 2027 | en continu depuis le 17/12/2026, toutes les 10 minutes : **2 573 éléments de 33 médias** le premier soir (dont 400 pages antérieures à la collecte) ; règles à figer avant le 03/01/2027 |
| Sites des candidats et des partis 2027 | en continu depuis le 17/12/2026 : **34 sources, 2 587 éléments** le premier soir (dont 1 913 pages antérieures) ; preuves dans le [registre](docs/registre_preuves.md) |
| Consultations Wikipédia | 2017 et 2022 collectés : **44 et 45 pages, 209 jours chacun, 9 196 et 9 405 relevés quotidiens** ; 2027 commencé : **48 pages, du 05/10/2026 à la veille**, relancé au fil de la campagne et de la liste des candidats |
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
| `collecte_contexte.py` | statistiques publiques officielles : INSEE (prix, énergie et carburants, opinion des ménages, chômage, dette publique), ministère de l'Intérieur (délinquance enregistrée) | fichiers publiés tels quels, avec leur empreinte ; contexte seulement, jamais de résultats électoraux |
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

Python 3.10 ou plus récent, bibliothèque standard seulement : rien à installer. Les collectes accèdent au réseau, gratuitement et sans clé : GDELT (`python -m electionxpress.collecte_gdelt`), flux RSS et sites (`python -m electionxpress.collecte_rss`, `--section sites`), Wikipédia (`python -m electionxpress.collecte_wikipedia`). Toutes les autres commandes travaillent hors ligne ; `python -m electionxpress.registre_preuves` régénère le registre des preuves.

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
| `docs/` | [Le cadrage](docs/cadrage.md) (règles, mesures, garde-fous) ; [la hiérarchie des sources](docs/hierarchie_sources.md) ; [le registre des preuves](docs/registre_preuves.md) (généré) ; notes de travail : [sites 2027](docs/sources_candidats_partis_2027.md), [test de l'API X](docs/plan_test_api_x.md) |
| [`audit/`](audit/README.md) | Le dossier d'audit : versions, collectes, décisions de l'IA, erreurs, RGPD, publications |
| [`articles/`](articles/README.md) | Les articles publiés sur X, datés |
| `config/` | Listes et paramètres (thèmes, lexiques, sources, fenêtres, météores), figés avant usage |
| `.github/` | Vérifications automatiques et modèles pour proposer une preuve ou débattre |
| `electionxpress/` | Le moteur d'analyse (Python) |
| `tests/` | Les tests, sur données fictives |

## Participer

Les remarques sur la **méthode** et le **code** sont bienvenues : voir [CONTRIBUTING.md](CONTRIBUTING.md). Pour apporter ou contester une preuve (candidature, soutien, site officiel), ou discuter la hiérarchie des sources, [ouvrez une *issue*](https://github.com/sgaiab/election_xpress/issues/new/choose) avec le modèle prévu. Ce dépôt n'est pas un lieu de débat politique.

## Citer ce projet

Voir [CITATION.cff](CITATION.cff) (bouton « Cite this repository » de GitHub).

## In English

**election_xpress** is an open, descriptive research project on the vocabulary of the French presidential campaigns of 2017, 2022 and 2027: themes, tone, argument forms, words specific to each period, ideas that surge and fade, and who sets the agenda (politicians, press or public). The documentation is in French; this section summarises it.

- **No forecasting, no profiling.** It never predicts results, never scores or ranks candidates, and only publishes aggregates. Every candidate is treated with exactly the same rules, and results per candidate are published for all of them at once or not at all.
- **Pre-registered.** Themes, lexicons, thresholds and source lists are written, dated and frozen with a SHA-256 fingerprint *before* the data they govern is collected; any change creates a new dated version. Every decision (who decided, why, what was rejected) is logged in the [decision journal](audit/09_journal_decisions.md), separately from exploratory tests.
- **A public source hierarchy.** A declared fact (a candidacy, a party's endorsement, a withdrawal) only counts with a rank-1 source (official acts, such as the Constitutional Council) or a rank-2 source (the party's or the campaign's own website, which has a legally responsible publisher). Social media posts, videos and interviews are rank 3: recorded, but not sufficient on their own, because they can be disowned. Press and Wikipedia are used to find evidence, never to prove it. The [hierarchy](docs/hierarchie_sources.md) is reusable for other analyses, and every piece of evidence, including the candidates the rule excludes, is published in a generated [evidence register](docs/registre_preuves.md), open to challenge through GitHub issue templates.
- **Near-zero cost, standard library only.** Python 3.10+, no dependencies. Sources: GDELT GKG 2.1 (press, all three elections), RSS feeds and Google News sitemaps (press, 2027), candidates' and parties' websites, Wikimedia pageviews, public statements from vie-publique.fr; X and YouTube come later. No access refusal is ever circumvented, and no copyrighted text is republished.
- **Safety by default.** A whitelist hook blocks any file outside expected locations, any file over 1 MB, any e-mail or IP address and any secret, locally and again in CI.

Status: design phase (V0.1), with real data already being collected: 4.2 million French-language press articles for the 2017 and 2022 campaigns (GDELT), continuous 2027 collection of 33 media and 34 political websites every 10 minutes, and daily Wikipedia pageviews for 2017, 2022 and, so far, 2027 (about 45 pages each). No analysis is run before the protocol is frozen. Collection rules are to be frozen before 3 January 2027; first results cover 2017 and 2022. Run the tests with `python -m unittest discover -s tests -t .`.

## Licences

- Code : [MIT](LICENSE).
- Textes de méthode (`docs/`, `audit/`, `articles/`) : [CC BY 4.0](LICENSE-docs), réutilisation libre en citant la source.

## Reste à faire

- Figer V0.1-collecte (sources presse, sites politiques, pages Wikipédia) avant le 03/01/2027, empreinte publiée.
- Justifier l'officialité des sites restants et chercher les preuves des candidats en attente ([registre](docs/registre_preuves.md)).
- Collecter les parrainages publiés par le Conseil constitutionnel (fin janvier 2027).
- Vérifier les noms de champs du fichier vie-publique (`config/sources.json`) sur le vrai fichier.
- Classement par IA (émotion, agressivité, forme de l'argument, position par candidat), dans le budget de 100 € par mois au maximum, toutes dépenses comprises.
- Calibrer les seuils des météores sur 2017, puis figer.
