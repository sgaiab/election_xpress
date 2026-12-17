# Plan de test de l'API X (brouillon du 09/12/2026)

But : savoir, **avant de figer le protocole**, ce que l'API X permet vraiment pour 2017, 2022 et 2027, et à quel prix. Aucun appel n'est fait sans l'accord explicite de l'utilisateur, étape par étape, montant à l'appui. Aucun résultat de ce test n'est publié : il sert à écrire le protocole.

## 0. Ce que l'utilisateur fait lui-même (Claude ne le fait pas)

1. Créer le compte développeur sur la console X et accepter les conditions.
2. **Fixer un plafond de dépense** dans la console (option « Spending limit » : au-delà, les requêtes sont bloquées). Proposition : **10 $** pour tout le test.
3. Acheter le crédit correspondant, sans recharge automatique.
4. Créer le jeton d'accès (« Bearer token ») et le ranger dans une variable d'environnement de Windows, `X_BEARER_TOKEN`. Le jeton n'est jamais collé dans la conversation, jamais écrit dans un fichier du dépôt (les règles de sécurité du dépôt le bloquent).
5. Lire la politique développeur de X (voir § 6) : la page n'a pas pu être lue automatiquement.

## 1. Ce que dit la documentation officielle (lue le 09/12/2026, à revérifier dans la console)

| Point | Documentation | Source |
|---|---|---|
| Modèle | paiement à l'usage, par crédits, sans abonnement | docs.x.com/x-api/getting-started/pricing |
| Lecture d'un post | 0,005 $ par post renvoyé (dédoublonné sur 24 h) | idem |
| Comptage sur toute l'archive | 0,010 $ par requête | idem |
| Tendances | 0,010 $ par requête | idem |
| Plafond | 3 millions de posts lus par mois ; au-delà, offre Entreprise | idem |
| Recherche sur toute l'archive | `GET /2/tweets/search/all`, depuis mars 2006, 10 à 500 posts par page | docs.x.com/x-api/posts/search/introduction |
| Comptage sur toute l'archive | `GET /2/tweets/counts/all`, par minute, heure ou jour, 31 jours par réponse | docs.x.com/x-api/posts/counts/introduction |
| Longueur de requête | 1 024 caractères (4 096 en Entreprise) ; le schéma du comptage dit 4 096 : à vérifier | docs.x.com/x-api/posts/search/integrate/operators |
| Opérateurs utiles | `lang:`, `has:hashtags`, `is:retweet`, `is:quote`, `is:reply`, `retweets_of:`, `quotes_of_tweet_id:`, `from:`, `to:`, `conversation_id:` | idem |
| Tendances | `GET /2/trends/by/woeid/:woeid` : tendances du moment seulement ; aucun historique trouvé | docs.x.com/x-api/trends/trends-by-woeid/introduction |
| Non vérifié | limites de fréquence des requêtes ; texte de la politique développeur ; prix des tendances personnalisées | — |

## 2. Les tests, du moins cher au plus cher

Règle commune : chaque requête qui vise un candidat est construite **avec la même règle pour tous** les candidats de l'élection (liste de `config/lexicons.json`). Fenêtres F1 à F3 de `config/elections.json` ; les comptages sont pris **par jour**.

### T1. Le comptage fonctionne-t-il sur toute l'archive ? (≈ 0,05 $)
Une requête générique (`presidentielle lang:fr`) sur F1 2017. On vérifie : réponse obtenue, découpage par jour, nombre de pages, coût réellement débité dans la console. **Arrêt et point avec l'utilisateur avant T2.**

### T2. Les hashtags ont-ils reculé ? (≈ 0,50 $)
Pour chaque élection (fenêtres F1 à F3), et pour les 120 derniers jours de 2026 comme point « aujourd'hui » :
- `presidentielle lang:fr` (mot simple) ;
- `presidentielle lang:fr has:hashtags` (le même, avec au moins un hashtag) ;
- `#presidentielle{AAAA} lang:fr` (hashtag générique de l'année).

Mesure : part des posts qui portent un hashtag, par élection. À vérifier en même temps : si le mot `presidentielle` attrape aussi les hashtags qui le contiennent.

### T3. Même mesure, candidat par candidat (≈ 3 $)
Pour les 11 candidats de 2017 et les 12 de 2022 : `"Prénom Nom" OR Nom lang:fr`, puis la même requête avec `has:hashtags`. Mesure : part des posts qui citent un candidat et portent un hashtag, **publiée pour tous les candidats en même temps, dans le même format**. Pas de 2027 tant que les candidats ne sont pas déclarés.

### T4. Repost, citation, réponse aux comptes officiels (≈ 2 $)
Pour chaque candidat, à partir de son compte officiel (relevé avec la date) : comptage de `retweets_of:compte` et de `to:compte is:reply`. Les citations demandent l'identifiant de chaque post cité (`quotes_of_tweet_id:`) : testées sur 3 posts officiels par élection seulement. Ces signaux restent attachés au post, jamais à son auteur.

### T5. Échantillon de posts (≈ 2,50 $)
50 posts par fenêtre et par élection, soit 450 posts : `presidentielle lang:fr`, avec les champs `created_at`, `lang`, `entities`, `referenced_tweets`, `conversation_id`, `public_metrics`. On vérifie : champs réellement renvoyés, posts de 2017 encore présents, part des posts dont le texte est tronqué ou vide. Les textes restent en local, ne sont jamais publiés, et sont effacés à la fin du test (seuls les comptes rendus agrégés restent).

### T6. Tendances du moment (≈ 0,01 $)
Une requête des tendances pour la France. On regarde si les tendances renvoyées sont des hashtags, des mots ou des « histoires », et si un historique existe. Les archives de tendances par des sites tiers seront examinées à part, sans achat.

**Total prévu : environ 8 $, sous un plafond de 10 $ fixé dans la console.**

## 3. Ce qu'on en tirera pour le protocole

- La porte d'entrée de X : hashtag, nom du candidat, ou les deux (cadrage § 4).
- La part des posts avec hashtag par élection, publiée comme limite de comparaison.
- Le coût réel d'une collecte complète par fenêtre, comparé au budget de 100 € par mois.
- Les biais propres à l'archive : posts supprimés et comptes suspendus depuis 2017 manquent ; le comptage d'aujourd'hui sur 2017 n'est pas celui de 2017.

## 4. Trace

Chaque appel est noté dans `audit/02_journal_collectes.md` (date, requête, nombre de posts, coût débité). Le coût cumulé est comparé au plafond après chaque test.

## 5. Ce qui reste à écrire avant T1

Un petit outil d'appel (`electionxpress/x_api_test.py`) : lit le jeton dans `X_BEARER_TOKEN`, refuse de partir sans un plafond de requêtes donné en argument, écrit chaque réponse brute et son empreinte dans `donnees/x_test/`, et tient le compte des requêtes et des posts lus. Testé hors ligne avant tout appel réel.

## 6. Questions ouvertes à la politique développeur de X

La page de la politique n'a pas pu être lue (réponse « 402 »). À vérifier par l'utilisateur ou plus tard :
- conservation et partage : identifiants seulement ? durée ?
- obligation d'effacer un post supprimé sur X ;
- règles sur le fait de déduire des opinions politiques : le cadrage ne classe jamais les comptes, seulement les posts, mais il faut s'assurer que l'analyse agrégée par candidat est permise ;
- usage de recherche et publication de résultats agrégés.
