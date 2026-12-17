# election_xpress : analyse sémantique des présidentielles 2017, 2022, 2027, sur X et dans la presse
**Sommaire** : [Brouillon des listes à figer](#brouillon-des-listes-à-figer-07122026) · [1. Fenêtres](#1-fenêtres-comptées-depuis-le-premier-tour) · [2. Deux corpus](#2-deux-corpus) · [2 bis. Sémantique par candidat](#2-bis-sémantique-par-candidat-ajouté-le-08122026-en-conception) · [3. Thèmes](#3-thèmes-liste-fermée) · [4. Ton](#4-ton) · [5. Forme de l'argument](#5-forme-de-largument) · [6. Polarisation](#6-polarisation-contenu-seulement) · [6 bis. Cartographie des thèmes de campagne](#6-bis-cartographie-des-thèmes-de-campagne-ajouté-le-07122026) · [6 ter. Qui influence qui : les politiques ou le débat sur X ?](#6-ter-qui-influence-qui--les-politiques-ou-le-débat-sur-x--ajouté-le-07122026) · [6 quater. Idées météores](#6-quater-idées-météores-ajouté-le-07122026-brouillon) · [7. Mots de chaque période](#7-mots-de-chaque-période) · [7 bis. Vocabulaire ascendant et lecture par FEEL](#7-bis-vocabulaire-ascendant-et-lecture-par-feel-ajouté-le-08122026-en-conception) · [8. Comptes influents](#8-comptes-influents-ajouté-le-07122026) · [9. Vérification](#9-vérification) · [9 bis. Piste d'audit](#9-bis-piste-daudit-ajouté-le-08122026) · [9 ter. Déclarations officielles seulement](#9-ter-déclarations-officielles-seulement-décidé-le-17122026) · [10. Ce qu'on ne fait pas](#10-ce-quon-ne-fait-pas) · [11. Protection des données](#11-protection-des-données-ajouté-le-08122026) · [12. Budget](#12-budget-décidé-le-08122026) · [13. Feuille de route](#13-feuille-de-route-décidée-le-09122026-ordre-changé-le-17122026)

## Brouillon des listes à figer (07/12/2026)

> **Projet en phase de conception (décembre 2026).** Tout ce document peut encore changer du jour au lendemain : mesures, sources, méthodes, seuils. Rien n'est figé tant que la version 1 du protocole n'a pas été gelée et son empreinte publiée ; c'est ce gel, et non ce brouillon, qui engagera le projet. L'historique du dépôt garde la trace de chaque changement.
>
> **Statut : brouillon à relire et à amender.** Une fois validées, ces listes sont figées par une empreinte SHA-256 et appliquées à l'identique aux trois élections. On ne les modifie plus après la première collecte, sinon les comparaisons ne valent plus rien. Un changement = une nouvelle version, datée, avec sa raison.

---

## 1. Fenêtres (comptées depuis le premier tour)

| Fenêtre | Début | Fin | 2017 | 2022 | 2027 |
|---|---|---|---|---|---|
| F1 début de campagne | J-105 | J-46 | 08/01 → 08/03/2017 | 26/12/2021 → 23/02/2022 | 03/01 → 03/03/2027 |
| F2 fin de campagne | J-45 | veille du 1er tour | 09/03 → 22/04/2017 | 24/02 → 09/04/2022 | 04/03 → 17/04/2027 |
| F3 entre-deux-tours | jour du 1er tour | veille du 2nd tour | 23/04 → 06/05/2017 | 10/04 → 23/04/2022 | 18/04 → 01/05/2027 |

Révisé le 07/12/2026 : l'ancienne fenêtre « 6 à 3 mois avant » est abandonnée, la collecte 2027 ne commençant qu'à la fin décembre. Dates 2027 mises à jour le 07/12/2026 : 1er tour le 18/04/2027, 2nd tour le 02/05/2027 (Conseil des ministres du 01/07/2026 ; décret de convocation encore à publier, à vérifier à sa parution). Événement extérieur à signaler : en 2022, F2 commence le jour de l'invasion de l'Ukraine.

Les jours de vote eux-mêmes sont inclus dans F3 pour le 1er tour, exclus pour le 2nd (le résultat change la nature des posts).

## 2. Deux corpus

**Corpus A, « générique » (le cœur de la comparaison).** Aucun nom de candidat : les mêmes mots pour les trois élections, donc comparable d'une année à l'autre. Un post entre dans le corpus s'il contient au moins un terme de la liste, est en français, et n'est pas un retweet.

- présidentielle, présidentielles, élection présidentielle, élections présidentielles
- #Presidentielle{AAAA}, #Présidentielle{AAAA}, #Presidentielles{AAAA} (AAAA = l'année de l'élection)
- premier tour, second tour, 1er tour, 2nd tour, 2d tour, deuxième tour
- candidat, candidate, candidats, candidature (seulement avec un terme électoral dans le même post)
- Élysée, Elysée, Elysee
- programme présidentiel, débat présidentiel, débat de l'entre-deux-tours, entre-deux-tours
- vote utile, vote blanc, abstention, barrage, front républicain
- sondage, sondages (seulement avec un terme électoral dans le même post)
- parrainages, 500 signatures

**Corpus B, « candidats » (pour la polarisation par camp).** Les noms des candidats officiellement retenus par le Conseil constitutionnel. Il diffère d'une élection à l'autre par nature : il sert à mesurer l'attaque contre le débat et le langage « eux / nous », pas à comparer des volumes entre années.

- 2017 (11) : Macron, Le Pen, Fillon, Mélenchon, Hamon, Dupont-Aignan, Lassalle, Poutou, Arthaud, Asselineau, Cheminade
- 2022 (12) : Macron, Le Pen, Zemmour, Mélenchon, Pécresse, Jadot, Hidalgo, Roussel, Dupont-Aignan, Lassalle, Poutou, Arthaud
- 2027 : la liste officielle n'existera qu'au printemps. Pour F1, on prend les candidatures déclarées à la date de collecte, avec leur date d'ajout, et on le signale comme une limite.

Règle de neutralité : tous les candidats d'une élection sont traités pareil (mêmes variantes d'écriture, mêmes surnoms courants ou aucun).

## 2 bis. Sémantique par candidat (ajouté le 08/12/2026, en conception)

But : décrire **le vocabulaire qui entoure chaque candidat** (mots employés, thèmes, ton, évolution), en classant **les posts** selon les hashtags qu'ils portent. Ce sont les posts qui sont rattachés à un candidat, **jamais les comptes qui les écrivent**.

**Porte d'entrée, même règle pour tous, figée avant la collecte**
- Pour chaque candidat : **tout hashtag contenant son nom** (forme normalisée : sans accents ni majuscules, prénom + nom ou nom seul), plus le **hashtag officiel de sa campagne** s'il en a un (relevé sur son site ou son compte officiel, avec la date).
- Cette règle capte aussi bien les hashtags de soutien que les hashtags hostiles qui contiennent le nom : on mesure le vocabulaire **autour** du candidat, pas celui de ses soutiens.
- Candidats de 2027 : ajoutés à la date de leur déclaration, avec cette date ; liste officielle du Conseil constitutionnel dès sa publication.

**Lecture des posts**
- Un post est rattaché au(x) candidat(s) dont il porte un hashtag. Un post qui porte les hashtags de plusieurs candidats est compté pour chacun et marqué « multiple » ; chaque résultat est aussi recalculé sans ces posts (contrôle de sensibilité).
- **Position du post envers chaque candidat cité** (classée sur son seul contenu) : un hashtag dit **de qui** on parle, pas **comment**. Un soutien d'un candidat X peut employer le hashtag de Y pour critiquer Y. La position est donc classée **par couple (post, candidat)** : pour chaque candidat cité (hashtag ou nom), soutien, critique, neutre ou information, non déterminé. Un même post peut être « critique de Y » et « soutien de X ». Le vocabulaire de chaque candidat est ensuite séparé selon ces positions, au niveau du message seulement.
- **Détournement des hashtags** : pour chaque hashtag officiel de campagne, part des posts qui critiquent le candidat qu'il désigne. Mesure identique pour tous, publiée pour tous ; son évolution par fenêtre montre quels hashtags sont investis par les adversaires, et quand.
- **Validation propre à ce volet** : un échantillon de même taille par candidat, classé à la main à l'aveugle (sans voir le classement automatique) ; seuil d'accord fixé avant de regarder. L'accord est publié **candidat par candidat** : si la classification se trompe plus souvent pour un candidat que pour les autres (ironie, vocabulaire propre à ses soutiens ou à ses adversaires), ses résultats sont signalés comme moins fiables, ou retirés.
- Mesures : vocabulaire ascendant et lecture par FEEL (section 7 bis), thèmes, ton, forme de l'argument, **mots distinctifs** de chaque candidat par rapport aux autres (log-odds), évolution par fenêtre.
- **Normalisation** : fréquences pour 10 000 mots. Les volumes de posts diffèrent beaucoup d'un candidat à l'autre ; ils sont publiés à part et ne servent jamais de base de comparaison du vocabulaire.
- **Échantillonnage** : même quota de posts lus par candidat et par fenêtre (sous réserve du budget), pour que les petits candidats ne soient pas mesurés avec moins de précision que les grands.

**Publication**
- Les résultats par candidat sont publiés **pour tous les candidats en même temps, dans le même format**, jamais pour un seul candidat isolément.
- Les autres volets (qui fixe l'agenda, idées météores, comptes météores) restent calculés **candidats en bloc**, comme décrit dans leurs sections.
- Limites publiées avec chaque résultat : un hashtag peut être détourné ; les posts sans hashtag de candidat ne sont pas comptés ; le sarcasme peut tromper la classification de la position.

## 3. Thèmes (liste fermée)

Chaque post reçoit **un thème principal** et au plus **un thème secondaire**.

| # | Thème | Contient notamment |
|---|---|---|
| 1 | Pouvoir d'achat et coût de la vie | prix, salaires, carburant, factures, inflation au quotidien |
| 2 | Travail et emploi | chômage, assurance chômage, conditions de travail |
| 3 | Retraites | âge de départ, pensions, réforme |
| 4 | Impôts, dette et dépenses publiques | fiscalité, déficit, services publics vus sous l'angle du coût |
| 5 | Économie et entreprises | croissance, industrie, entreprises, commerce, agriculture |
| 6 | Immigration | flux, asile, intégration |
| 7 | Sécurité et justice | délinquance, terrorisme, police, prisons |
| 8 | Identité, laïcité et religion | identité nationale, laïcité, islam, valeurs |
| 9 | Santé | hôpital, déserts médicaux, épidémies |
| 10 | Éducation et jeunesse | école, université, jeunes |
| 11 | Environnement et écologie | climat, réchauffement, biodiversité, pollution, pesticides |
| 12 | Europe, diplomatie et défense | UE, diplomatie, armée, OTAN |
| 13 | Institutions et démocratie | vote, abstention, 49.3, référendum, médias, élus |
| 14 | Logement | loyers, accès au logement |
| 15 | La campagne elle-même | sondages, meetings, alliances, coulisses, petites phrases, attaques personnelles sans sujet de fond |
| 16 | Énergie | nucléaire, pétrole, gaz, électricité, renouvelables, critiques des groupes pétroliers (dont Total) |
| 17 | Guerres et conflits | Ukraine, Palestine et Israël a minima, Syrie, Sahel, tout conflit armé |
| 18 | Probité et affaires judiciaires | emplois fictifs, mises en examen, enquêtes, conflits d'intérêts, moralisation de la vie publique ; mots de procédure seulement, jamais de nom de personne ou d'affaire |
| 0 | Hors thème | humour sans objet, spam, rien de politique |

Ajouté le 09/12/2026 (décision de l'utilisateur) : l'énergie est séparée de l'écologie (thème 16) et les guerres de l'Europe et de la défense (thème 17), pour voir si ces sujets se détachent d'une élection à l'autre. Les numéros 0 à 15 ne changent pas. Brouillon, à confirmer après l'exploration de F1 2017.

Le thème 15 est volontairement large : s'il grossit d'une élection à l'autre, c'est déjà un résultat (on parle de la course plus que des sujets).

## 4. Ton

- **Émotion dominante** : colère, peur, moquerie, espoir, neutre.
- **Agressivité** : 0 = aucune, 1 = mépris ou sarcasme, 2 = insulte, menace ou déshumanisation.

## 5. Forme de l'argument

Mesure descriptive, sans hypothèse posée sur son résultat.

| Code | Forme | Exemple type |
|---|---|---|
| P0 | Position sans argument | « Votez X. » « Jamais Y. » « X dégage. » |
| P1 | Position avec un argument | une raison donnée |
| P2 | Position nuancée | concession, condition, plusieurs aspects (« oui, mais… », « sauf si… ») |
| I | Information ou question, sans position | lien vers un article, question ouverte |

Mesures fixées à l'avance :
- part de P0 parmi les posts qui prennent position (P0 + P1 + P2) ;
- nombre de positions distinctes par thème (regroupement des positions, même règle pour les trois élections) ;
- marqueurs de nuance pour 1 000 mots : mais, cependant, pourtant, toutefois, néanmoins, sauf si, à condition que, en revanche, d'un côté, de l'autre, nuancer, ça dépend, pas forcément.

**Contrôle de longueur** : en 2017, les posts étaient limités à 140 caractères (280 à partir de novembre 2017, donc après l'élection). Toutes ces mesures sont aussi calculées sur les seuls posts de 140 caractères ou moins des trois élections.

## 6. Polarisation (contenu seulement)

- **Attaque contre débat** : un post qui vise une personne ou un camp, ou qui discute une idée.
- **« Eux / nous »** : présence d'un « nous » collectif opposé à un « eux » (eux, ces gens-là, les autres, les bobos, les fachos, les gauchistes, les élites… : la liste exacte sera établie sur un échantillon, puis figée).
- **Recouvrement des sujets entre camps** : dans le corpus B, quand on parle d'un candidat, à quel point la répartition des thèmes ressemble-t-elle à celle des autres ? Moins de recouvrement = des camps qui ne parlent plus des mêmes choses.

## 6 bis. Cartographie des thèmes de campagne (ajouté le 07/12/2026)

But : une carte des sujets de la campagne qui ne dit rien des candidats.

- **Corpus A seulement**, et avant toute analyse, les noms de candidats, de partis, leurs surnoms et les mots-dièse de campagne (liste figée) sont remplacés par des jetons neutres ([CANDIDAT], [PARTI], [CAMPAGNE]). Sans ça, les regroupements se feraient autour des personnes plutôt que des sujets.
- **Deux niveaux** :
  1. *Carte fermée* : les 18 thèmes de la liste, chacun représenté par une bulle dont la taille est sa part des posts ; deux bulles sont proches quand les thèmes apparaissent souvent ensemble dans les mêmes posts.
  2. *Carte ouverte* : regroupement automatique des posts par proximité de sens (représentation vectorielle calculée en local avec un modèle libre, gratuit), pour faire apparaître les sous-sujets et les sujets imprévus qui ne rentrent pas dans la liste (exemple type : un événement international qui surgit pendant la campagne). Chaque groupe est nommé à partir de ses mots distinctifs et d'exemples, puis rattaché, si possible, à un thème de la liste fermée.
- **Évolution** : une carte par fenêtre (F1, F2, F3) et par élection, avec les mêmes réglages ; on suit les sujets qui naissent, grossissent, fusionnent ou disparaissent.
- **Couleur des bulles** : le ton dominant ou la part de positions sans argument, jamais un candidat ou un camp.
- **Garde-fous** : réglages du regroupement fixés avant de regarder les résultats ; vérification à la main d'un échantillon de chaque groupe ; un groupe trop petit (moins de 0,5 % des posts) n'est pas affiché.

## 6 ter. Qui influence qui : les politiques ou le débat sur X ? (ajouté le 07/12/2026)

Question : les responsables politiques imposent-ils les sujets et les mots du débat, ou reprennent-ils ce qui monte sur X ?

- **Deux groupes, comparés en bloc** : les « politiques » (candidats, responsables de partis, parlementaires et membres du gouvernement : liste publique, figée avant la collecte) et le « public » (tous les autres comptes, sans les partages de posts politiques). Les politiques sont traités **comme une seule catégorie**, jamais candidat par candidat ni camp contre camp.
- **Mesure 1, l'avance d'un groupe sur l'autre** : pour chaque thème, une courbe jour par jour de sa part chez les politiques et chez le public. On regarde si les variations d'un groupe annoncent celles de l'autre, avec un décalage de 1 à 7 jours, au-delà de ce que l'autre groupe faisait déjà.
- **Mesure 2, qui dit le premier** : pour les sujets nouveaux (carte ouverte) et les expressions nouvelles (mots ou formules absents de la période précédente), qui les emploie en premier, et combien de temps l'autre groupe met à les reprendre. « Descente » quand le public reprend les politiques, « remontée » dans l'autre sens.
- **Le piège principal, l'actualité** : un événement fait réagir les deux groupes en même temps, sans que l'un influence l'autre. Les médias et journalistes sont donc suivis comme troisième groupe, et un sujet que les médias lancent en premier n'est compté ni en descente ni en remontée.
- **Contrôle au hasard, comme au labo** : on recommence le calcul avec les courbes décalées au hasard dans le temps. Une influence n'est retenue que si elle fait nettement mieux que ces faux décalages (seuil fixé à l'avance).
- **Données** : pour 2027, un échantillon dédié des posts des comptes politiques. Pour 2017 et 2022, seulement si l'accès aux archives est obtenu, et à condition qu'il y ait assez de posts politiques dans l'échantillon à 1 % ; sinon, mesure faite sur 2027 seul.
- **Statut : exploratoire.** Avec le budget de 100 € par mois (section 12), les courbes quotidiennes par thème restent bruitées : seules les influences fortes seront visibles. Une absence de résultat ne prouvera pas une absence d'influence.

## 6 quater. Idées météores (ajouté le 07/12/2026, brouillon)

But : repérer les idées, propositions ou formules qui flambent pendant une courte période puis disparaissent du débat, sans juger de leur bien-fondé ni de leur camp.

- **Unité suivie** : un sous-sujet de la carte ouverte (6 bis) ou une expression nouvelle (mot ou formule de 2 à 4 mots absente de la période précédente), noms de candidats et de partis masqués.
- **Définition, fixée avant de regarder** : part quotidienne de l'idée au moins N fois sa médiane sur la fenêtre pendant au plus deux semaines, puis retombée sous un seuil bas sans y revenir avant la fin de l'élection. Valeurs de N et des seuils à fixer sur 2017, puis figées et appliquées à l'identique à 2022 et 2027.
- **Mesures** : nombre de météores par fenêtre et par élection, durée de vie, hauteur et vitesse de retombée, thème de rattachement, ton dominant. Comparaison : la campagne de 2027 brûle-t-elle plus d'idées, plus vite, que celle de 2017 ?
- **Contrôle** : un pic causé par un événement extérieur (attentat, guerre, catastrophe) est marqué comme tel ; même contrôle au hasard que pour l'influence (décalages aléatoires) pour vérifier que le nombre de météores dépasse ce que le bruit produirait.
- **Second temps, traçage de la source** : pour chaque météore, qui l'emploie en premier parmi les déclarations des candidats (en bloc), la presse et plus tard X, et le délai de reprise par les autres. Même règle qu'en 6 ter : les candidats sont traités comme un seul groupe, une idée lancée d'abord par les médias n'est attribuée ni aux politiques ni au public. Les résultats publiés comptent les sources par groupe (candidats, presse, public), jamais candidat par candidat.

## 7. Mots de chaque période

- Les mots les plus fréquents (hors mots vides).
- Surtout les **mots distinctifs** : ceux qui sont nettement plus fréquents dans une fenêtre que dans les autres (mesure de type log-odds, avec un seuil minimal d'occurrences).

## 7 bis. Vocabulaire ascendant et lecture par FEEL (ajouté le 08/12/2026, en conception)

Principe : **on ne choisit pas les mots, ceux qui postent les choisissent.** Aucun dictionnaire n'est fourni au départ : le vocabulaire est recensé tel qu'il est employé, puis lu après coup avec un lexique publié par des chercheurs avant le projet.

**Étapes**
1. **Recenser** tous les mots employés dans les posts des hashtags suivis.
2. **Mesurer** leur fréquence, leur volume et leur évolution par fenêtre et par élection ; repérer les mots qui apparaissent ou disparaissent.
3. **Comparer à FEEL** (French Expanded Emotion Lexicon, environ 14 000 mots français annotés par émotion et par polarité) : quelle part du vocabulaire porte une émotion, laquelle, et comment cette part évolue d'une élection à l'autre.

**Les seuls choix de l'équipe, figés avant la collecte**
- **La porte d'entrée (hashtags suivis)** : soit des hashtags génériques seulement, soit les hashtags officiels de tous les candidats selon la même règle. Jamais ceux d'un seul camp. Liste figée et publiée.
- **Le découpage en mots** : règles de regroupement (singulier/pluriel, expressions comme « pouvoir d'achat »), mots vides retirés, identiques pour les trois élections.
- **Le seuil minimal** d'occurrences pour qu'un mot compte.
- **La normalisation** : fréquences relatives (pour 10 000 mots), jamais de volumes bruts entre élections.

**Ce que FEEL ne voit pas, publié avec chaque résultat**
- **Le taux de couverture** : part des mots employés que FEEL reconnaît. Sa variation entre 2017 et 2027 est un résultat en soi.
- **Les mots fréquents absents de FEEL** (argot, néologismes, hashtags) : publiés comme vocabulaire propre à la campagne.
- **L'ironie et le sarcasme**, que FEEL ne détecte pas : limite signalée.
- **Les émojis** : lecture possible avec un classement publié de leur tonalité (Emoji Sentiment Ranking, 2015), figé de la même façon.

**À vérifier avant le gel** : licence et version de FEEL (et du classement des émojis), empreinte des fichiers utilisés. Les vecteurs de la « carte ouverte » (6 bis) restent un complément ultérieur.

## 8. Comptes influents (ajouté le 07/12/2026)

Le corpus couvre déjà tout le monde, pas seulement les politiques. Ce volet distingue les comptes qui pèsent dans le débat et mesure leur rôle.

**Qui est « influent » : un critère objectif, fixé avant la collecte.**
- Pour chaque fenêtre : les comptes qui cumulent le plus de partages et de réponses reçus sur les posts du corpus (par exemple les 1 % du haut). On n'utilise pas les vues, qui n'existent que depuis fin 2022, donc pas comparables avec 2017.
- Le nombre d'abonnés au moment du post sert de contrôle, pas de critère principal.

**Compléments retenus le 09/12/2026** (sélection toujours tirée du corpus : aucune liste de départ choisie à la main, aucune lecture de l'historique des comptes) :
1. **Gel de la liste** : pour chaque fenêtre et chaque élection, la liste des comptes influents est figée (identifiant, critère atteint, date), avec son empreinte SHA-256, et inscrite au dossier d'audit. Tout ajout ou retrait ultérieur donne une nouvelle version datée, avec sa raison.
2. **Liste d'exclusion « politiques »** : élus (députés, sénateurs, députés européens), membres du gouvernement et candidats déclarés ou retenus, en fonction pendant chaque élection, tirés des listes officielles. Figée à part avec son empreinte. Un compte qui y figure est rangé dans le groupe « politiques », jamais dans les influenceurs ; s'il y est ajouté plus tard, la liste des influents change de version.
3. **Abonnés, filtre secondaire seulement** : le nombre d'abonnés, fourni gratuitement avec chaque post, peut servir de seuil plancher pour écarter le bruit (seuil fixé avant la collecte), jamais de critère principal.
4. **Vérification et limites** :
   - un échantillon de comptes retenus (par exemple 20 par fenêtre, tirés au hasard avec graine notée) est vérifié à la main pour repérer les faux positifs (robots, comptes hors sujet) ; le taux d'erreur est publié, les seuils ne sont pas retouchés après coup ;
   - limites publiées avec la liste : c'est un échantillon des comptes visibles dans le corpus, pas une cartographie exhaustive ; les seuils sont arbitraires mais figés ; la liste ne vaut que pour sa fenêtre ; l'échantillon lu (budget) peut manquer des comptes influents.

**Catégories (classement manuel des comptes influents seulement, grille figée à l'avance)** : responsable politique ou parti ; média ou journaliste ; éditorialiste ou intellectuel ; militant ou influenceur politique ; personnalité hors politique ; compte anonyme à forte audience ; compte suspect (comportement automatisé ou coordonné).

**Mesures.**
- **Concentration** : quelle part des partages va aux 1 % de comptes les plus relayés ? Le débat est-il plus concentré en 2027 qu'en 2017 ?
- **Qui fixe l'agenda** : un thème apparaît-il d'abord chez les influents puis dans le reste du corpus, ou l'inverse ? (comparaison des courbes jour par jour, avec un décalage)
- **Écart de ton et de forme** : agressivité, part de P0 (position sans argument), « eux / nous » chez les influents contre le reste.
- **Poids de chaque catégorie** : les médias pèsent-ils moins et les militants ou anonymes plus d'une élection à l'autre ?
- **Ce qui se diffuse** : les posts P0 ou agressifs sont-ils plus partagés que les posts argumentés, à audience égale ?
- **Super posteurs (ajouté le 08/12/2026)** : les comptes qui publient le plus, repérés par leur **comportement seulement** (volume, régularité, rafales, coordination). Certains sont politiques, d'autres non : **on ne les classe pas par parti ni par opinion.** Mesure publiée : la part des posts produite par le 1 % des comptes les plus actifs, globalement et par hashtag de campagne (même règle pour tous les candidats), et son évolution d'une fenêtre à l'autre.

**Les comptes « météores » : mise en avant anormale (redéfini le 08/12/2026).**

But : mesurer la progression de l'amplification artificielle (propagande) **en masse**, jamais au niveau d'un individu.

*Définition* : un compte d'apparence ordinaire, avec très peu d'abonnés, dont un ou plusieurs posts sont **anormalement mis en avant** (likes et reposts sans rapport avec sa taille) pendant une courte période, puis qui retombe dans l'anonymat. Au moment de la détection, on ne sait **pas** si c'est un particulier amplifié à son insu, un acteur du réseau ou un compte de propagande : seule l'étape 2 peut l'indiquer.

*Partage des rôles (décidé le 08/12/2026)* : l'**identification** (étape 1) est automatique ; la **qualification** (étape 2) est faite **à la main par l'utilisateur**, selon la grille figée ci-dessous. Aucune IA ne lit les comptes.

*Étape 1, détection automatique (sans jugement sur le compte)* :
- rapport réactions / abonnés très au-dessus de la normale (seuil fixé sur 2017, puis figé) ;
- **pas de gros relais** en tête de diffusion (une citation ou un repost par un compte à forte audience expliquerait une viralité spontanée) ;
- amplificateurs groupés : nombreux petits comptes qui repartagent directement l'original dans les premières minutes, par grappes, souvent récents, souvent les mêmes d'un météore à l'autre ;
- contrôle au hasard : la coordination n'est retenue que si elle dépasse nettement ce que donnent des décalages aléatoires (un débat télévisé fait aussi réagir tout le monde en même temps).

*Étape 2, qualification manuelle du météore par l'utilisateur (grille figée avant de regarder les comptes)* :
- seuls les critères ci-dessous sont relevés, tous de comportement ; **aucune opinion ni affiliation politique n'est notée**, même si elle est visible ;
- chaque qualification est inscrite avec la date et le critère décisif ; un second passage sur un échantillon, quelques semaines plus tard, mesure la constance du jugement ;
- histoire : ancienneté, activité avant la campagne, sujets variés ou seulement politiques, compte dormant réveillé juste avant le pic ;
- liens avec les amplificateurs : interactions antérieures, présence dans d'autres opérations (amplificateur ailleurs) ;
- trajectoire après le pic : vie normale, nouveaux pics, silence, renommé (on suit l'identifiant), passé en privé, suspendu, supprimé.
- Catégories : **lambda amplifié** / **relais intégré** / **compte de façade** / **indéterminé**. « Indéterminé » est une réponse à part entière ; on publie la répartition, jamais un cas.

*Les réactions des amplificateurs* : deux décisions séparées, prises par réaction et non par compte :
- **partisane ou non**, d'après **le contenu de la réaction seulement** (texte d'une réponse ou d'une citation ; un repost sans texte reste « non déterminé ») ;
- **coordonnée ou non** (critères de l'étape 1, comportement seulement).
Partisan ne veut pas dire prémédité : un soutien qui réagit vite à son candidat est spontané. L'amplification organisée = partisane **et** coordonnée. **Les comptes ne sont pas lus** pour déduire une opinion : la politique développeurs de X interdit de déduire des informations sensibles, comme l'affiliation politique, sur un utilisateur, et le projet s'y tient. La base ne garde aucune opinion rattachée à un compte. Vérification : environ 200 réactions classées à la main à l'aveugle.

*Données* : les likes sont privés depuis juin 2024 (seul leur nombre est public). Les amplificateurs sont identifiés par les **reposts, citations et réponses**, publics et horodatés. 2027 : relevés répétés des compteurs dans les premières heures. 2017 et 2022 : les archives donnent les abonnés et le compteur de reposts au moment de chaque repost ; le chemin de diffusion restera partiel.

*Mesures d'ensemble* : nombre de météores par fenêtre et par élection, répartition par catégorie, thèmes, mots et ton qu'ils portent, durée de survie de l'idée après le pic, vagues de comptes créés peu avant la campagne ou disparus en même temps. Question : la part des idées qui passent par des voix ordinaires amplifiées artificiellement augmente-t-elle de 2017 à 2027 ?

*Vérité de terrain* : la méthode doit retrouver des campagnes déjà documentées publiquement (Macron Leaks 2017, réseaux décrits par Viginum). Si elle ne voit pas ce qui est connu, ses autres résultats ne valent rien.
- *Limite importante* : un échantillon à 1 % (2017, 2022) ne voit qu'une petite fraction des posts de chaque compte. Seuls les très gros pics sont détectables, et un compte peut « disparaître » de l'échantillon par simple hasard. La vérification du statut (suspendu, supprimé) n'est fiable qu'avec un accès direct aux comptes. Pour 2027, la collecte en continu permet un suivi bien meilleur.
- *Règle* : les météores sont décrits en nombre et par caractéristiques. Un compte n'est nommé que s'il s'agit d'un acteur public, jamais d'un particulier, même s'il a été suspendu.

**Conséquences sur les données.**
- Les partages (retweets) sont gardés pour les mesures de diffusion. Ils restent exclus des mesures de contenu (thèmes, ton, mots).
- L'identifiant du compte est conservé sous forme chiffrée (empreinte) pour tout le monde. Le nom n'est conservé que pour la liste des comptes influents, qui sont des acteurs publics.
- On publie des résultats par catégorie. Un nom n'apparaît que pour des acteurs publics de premier plan (élus, partis, médias), et jamais pour un particulier, même très suivi.

## 9. Vérification

- Environ 300 posts par élection, tirés au hasard, classés à l'aveugle par l'utilisateur sur les mêmes grilles.
- Seuil d'accord entre l'utilisateur et le classement automatique fixé avant de regarder (par exemple kappa ≥ 0,6 pour les thèmes).
- Une méthode simple par lexique sert de témoin : si le classement par IA ne fait pas mieux, on le dit.

## 9 bis. Piste d'audit (ajouté le 08/12/2026)

But : pouvoir défendre chaque résultat publié face à un contradicteur, preuves à l'appui. Le dossier d'audit (`election_xpress\audit\`) est tenu **dès le début**, avant la première collecte.

1. **Antériorité des règles** : l'empreinte SHA-256 du protocole figé est publiée et horodatée de façon externe (post daté, plus dépôt Zenodo/OSF ou OpenTimestamps) **avant** la collecte. Chaque version de règle est conservée, datée, avec sa raison, y compris les versions abandonnées.
2. **Traçabilité** : chaque résultat porte l'empreinte de la configuration, du code et des données brutes. Les données brutes ne sont jamais modifiées ; chaque collecte est journalisée (date, source, requête, volume). Une seule commande régénère tous les graphiques ; un chiffre qui ne se reproduit pas est retiré.
3. **Décisions de l'IA** : journal par décision (version du modèle, version et empreinte de l'instruction, décision, justification courte). Stabilité mesurée par un second passage sur échantillon ; accord avec le classement manuel publié, même mauvais.
4. **Neutralité** : seuils et critères identiques pour tous ; test interne de symétrie (à comportement égal, la méthode ne détecte pas plus un camp qu'un autre) ; vérité de terrain publiée (campagnes déjà documentées) ; analyses de sensibilité (seuils ±20 %).
5. **Publication** : page de méthode liée à chaque résultat ; code et données agrégées publiés ; données brutes non publiées (conditions de X, protection des personnes), accessibles à des chercheurs sur demande ; formulations proportionnées (« compatible avec », pas « preuve ») ; journal des erreurs public.
6. **RGPD** : registre des traitements tenu à jour (données, finalité, durée, effacements).
7. **Relecture** : double relecture IA (Claudio et ChatGPT) et, si possible, un relecteur humain extérieur avant le premier résultat publié.
8. **Transparence des décisions (décidé le 17/12/2026)** : chaque décision est rendue totalement transparente dans `audit/09_journal_decisions.md` — quoi, quand, qui (l'utilisateur, ou l'utilisateur sur proposition de Claude), pourquoi, ce qui a été écarté, où c'est écrit. Un **essai** n'est pas une décision : il est signalé comme tel et rien de publiable n'en est tiré.

## 9 ter. Déclarations officielles seulement (décidé le 17/12/2026)

Règle générale, la même pour tous : **on ne se fonde que sur des déclarations officielles**, vues à leur source.

- **Où doit figurer une déclaration structurante** (précisé le 17/12/2026, décision de l'utilisateur) : candidature, soutien, retrait ou changement de soutien ne sont retenus que s'ils figurent **sur le site du parti ou sur le site de campagne** du candidat. Ces sites ont un directeur de publication responsable : leur contenu ne peut pas être renié. Un message sur un réseau social (X, Facebook, Instagram, YouTube…), une vidéo ou une interview ne suffisent pas : un compte peut être renié (« ce n'est pas moi qui le tiens », « erreur de republication »). Ils servent d'indice pour chercher la déclaration sur un site.
- **Hiérarchie des sources** (décidée le 17/12/2026 par l'utilisateur) : chaque preuve porte son rang. Document de référence, réutilisable pour d'autres analyses et ouvert au débat sur GitHub : [hiérarchie des sources](hierarchie_sources.md) ; tout ce qui fonde les listes (preuves, sites, soutiens, candidats écartés) est publié dans le [registre des preuves](registre_preuves.md).

  | Rang | Sources | Exemples |
  |---|---|---|
  | 1 – Actes officiels | documents publiés par une institution, à valeur juridique | parrainages publiés par le Conseil constitutionnel ; liste officielle des candidats ; déclaration d'un mandataire financier ou d'une association de financement au Journal officiel |
  | 2 – Sites responsables | site du parti, site de campagne (directeur de publication) | page « Parrainer le candidat » d'un site de campagne ; communiqué d'un parti |
  | 3 – Paroles du candidat | compte officiel sur un réseau social, vidéo, interview, meeting | vidéo « Je suis candidat » ; annonce à la télévision |
  | hors rang | presse, Wikipédia, sites de synthèse | servent à trouver, jamais à prouver |

  - **Seuil** : une déclaration structurante n'est retenue qu'avec une preuve de **rang 1 ou 2**. Une preuve de rang 3 seule est notée (« en attente, rang 3 ») et publiée, mais ne compte pas.
  - **Contradiction** : quand deux sources se contredisent, **le rang le plus élevé l'emporte** ; la contradiction est notée avec ses deux preuves.
- **Candidature** : déclaration du candidat lui-même, sur son site de campagne ou le site de son parti. Une rumeur, une intention prêtée ou un « pressenti » ne suffit pas.
- **Soutien d'un parti** : décision de ses instances ou communiqué publié par le parti lui-même. La parole de son président dans la presse ou en meeting ne suffit pas (cas de l'UDR pour Le Pen, 17/12/2026), pas plus qu'une déclaration individuelle d'un membre.
- **Retrait ou changement de soutien** : même exigence, daté du jour de la déclaration officielle ; le passé n'est pas réécrit.
- **Site officiel** : il se présente lui-même comme officiel, ou il est désigné par le candidat ou le parti. Une adresse devinée n'entre qu'après vérification (exemple : glucksmann2027.fr, site parodique, exclu).
- La presse, Wikipédia et les sites de synthèse servent à **trouver** une déclaration, jamais à la **prouver**. Chaque preuve est notée (lien et date) dans la configuration.
- Tant que la preuve manque, l'élément est « en attente » et la liste des attentes est publiée.
- **Listes vivantes** (décidé le 17/12/2026) : la liste des candidats et celle des soutiens sont mises à jour en continu selon les déclarations officielles ; chaque ajout ou retrait est daté, avec sa preuve, et le passé n'est pas réécrit. Le gel fige la règle, pas le contenu de ces listes.

## 10. Ce qu'on ne fait pas

- Aucun profilage du public : on ne garde ni les noms de compte ordinaires (seulement une empreinte chiffrée), ni de classement politique des personnes. Seuls les comptes influents, acteurs publics, sont nommés et classés par catégorie de rôle (pas par opinion).
- Aucune prédiction de résultat.
- Aucun contournement d'un refus d'accès (décidé le 17/12/2026) : un site qui refuse nos programmes (403, boucle de redirection, exigence de JavaScript) n'est collecté ni directement, ni par un intermédiaire (lecteur de flux, service qui fabrique des flux, agrégateur, changement d'identifiant). Seule voie : l'autorisation écrite du site. Les médias concernés restent couverts par GDELT.
- Rien de publié pendant la période de réserve électorale.
- Aucune citation exacte d'un compte ordinaire dans les publications (une phrase recopiée permet de retrouver son auteur) : on paraphrase.

## 11. Protection des données (ajouté le 08/12/2026)

Détail et suivi dans le registre des traitements (`audit/07_registre_rgpd.md`).

- **Empreinte à clé secrète** : l'identifiant de chaque compte est remplacé dès la collecte par une empreinte HMAC-SHA-256. Une empreinte simple ne suffit pas (n'importe qui pourrait recalculer celle d'un identifiant connu). La clé reste sur le poste de l'utilisateur, jamais dans le dépôt.
- **Conservation** : données brutes gardées **12 mois au maximum** après le second tour de la dernière élection analysée (au plus tard le 02/05/2028). **Suppression anticipée** si le projet est abandonné ou si les données ne sont plus nécessaires. La clé de l'empreinte est détruite en même temps. Ensuite, seuls les agrégats publiés restent.
- **Suppression à la source** : un post supprimé par son auteur disparaît de la base à la collecte suivante.
- **Information** : notice publique sur la page de méthode, avec un contact pour exercer ses droits.
- **Analyse d'impact** : rédigée avant la première collecte X.

## 12. Budget (décidé le 08/12/2026)

- **Plafond : 100 € par mois, toutes dépenses comprises** (lecture de l'API X et classement par IA). Aucun report d'un mois sur l'autre.
- Le plafond est **réglé techniquement** chez chaque fournisseur (limite de dépense de la console développeur X, limite du fournisseur d'IA), pour qu'un dépassement soit impossible et pas seulement interdit.
- **Répartition** entre lecture X et classement par IA : fixée dans le plan d'échantillonnage avant le gel, après un essai technique qui mesure le coût réel par post lu et par post classé.
- Hors période de collecte, pas de dépense : le plafond est un maximum, pas un objectif.
- **Abonnement Claude et son crédit API (ajouté le 17/12/2026)** : l'abonnement Claude de l'auteur est un outil de travail personnel, comme son ordinateur ou sa connexion, et reste hors du budget du projet. Le crédit API mensuel qu'il inclut (100 $ par mois avec l'offre Max, expiré en fin de mois, sans report) peut servir au classement par IA. Il n'entre pas dans le plafond de 100 €, mais chaque usage est inscrit au journal des collectes, avec le montant consommé, le mois et l'origine du crédit, pour que le coût réel reste traçable. Les appels s'arrêtent d'eux-mêmes quand le crédit est épuisé ; aucun crédit acheté en plus sans accord.
- Chaque dépense est inscrite dans le journal des collectes (`audit/02_journal_collectes.md`, colonne « coût »).
- Limite à publier : même à 100 € par mois, l'échantillon reste une petite fraction des posts ; seuls les effets assez nets sont visibles, et une absence de résultat ne prouve pas une absence d'effet.

## 13. Feuille de route (décidée le 09/12/2026, ordre changé le 17/12/2026)

| Version | Périmètre | Nature |
|---|---|---|
| V0.1 | Presse | conception et essai exploratoire sur 2017 (en cours) |
| V0.1-collecte | Presse, RSS 2027 | règles de collecte seules (flux, champs gardés, fréquence), figées avant le 03/01/2027 |
| V0.2 | Presse | figée (analyse : gel, empreinte publiée, article de méthode) |
| V0.3 | Presse + X | conception du volet X, après le test de l'API (`docs/plan_test_api_x.md`) |
| V0.4 | Presse + X | figée |
| V0.5 | Presse + X + YouTube | conception du volet YouTube (API officielle uniquement) |
| Valpha | Presse + X + YouTube | figée : première version complète |

- **Changement d'ordre du 17/12/2026 (décision de l'utilisateur)** : la feuille de route du 09/12/2026 commençait par X (V0.1 et V0.2 pour X, la presse en V0.3). Elle commence désormais par la presse. Raison principale : **la presse est accessible gratuitement, alors que X oblige à payer dès le départ** (l'API X est en paiement à l'usage, sans accès gratuit en lecture). Les données presse de 2017 sont déjà collectées et explorées, sans compte ni paiement ; les possibilités réelles et le coût de l'API X ne seront connus qu'après un test court et plafonné ; la méthode commune (thèmes, masquage, idées météores, seuils) se fige mieux sur une source sûre, X s'y branchant ensuite comme une source de plus. Les posts de X restent récupérables après coup par la recherche sur toute l'archive (hors posts supprimés entre-temps).
- **Base presse et complément RSS (précisé le 17/12/2026, décision de l'utilisateur)** : GDELT est la base presse des trois élections ; toute comparaison entre 2017, 2022 et 2027 repose sur GDELT seul, où les 40 médias de la liste sont traités de la même façon. Le RSS (flux ou plans « Google Actualités ») n'est qu'un complément pour 2027 et ne couvre que 35 médias sur 40 : lesechos.fr, lepoint.fr, marianne.net, sudouest.fr et lavoixdunord.fr refusent tout accès automatisé. Toute analyse de 2027 qui utilise le RSS (résumés, titres complets, rapidité) **soit se restreint aux 35 médias couverts, soit publie la couverture par média** à côté du résultat, pour qu'aucun média ne pèse moins sans que ce soit dit. Le choix entre les deux est fait avant de regarder les résultats, et le même pour tous.
- **Collecte et analyse figées séparément pour le RSS de 2027** : les flux RSS ne sont pas archivés, la collecte doit donc commencer le 03/01/2027, avant que l'analyse puisse être figée. Les règles de collecte sont figées d'abord (V0.1-collecte) ; les règles d'analyse le sont ensuite (V0.2), **avant tout regard sur les données de 2027**. GDELT 2027 étant archivé, il peut être téléchargé après le gel de l'analyse.

- Une version figée est gelée **avant** la collecte qu'elle encadre, avec son empreinte inscrite dans `audit/01_versions_protocole.md`. Toute modification ultérieure donne une nouvelle version.
- Les sections du cadrage qui concernent X ou YouTube ne s'appliquent qu'à partir de leur version. D'ici là, elles restent des brouillons.
- Presse, brouillon pour V0.2 (décidé le 09/12/2026) : pour GDELT, le texte analysé est fait des **mots du titre repris dans l'adresse de l'article**, avec la même règle pour 2017, 2022 et 2027. GDELT ne fournit pas les titres en 2017 ; le vrai titre, quand il existe (2022, 2027), est gardé à part pour mesurer l'écart. Une adresse de moins de 4 mots n'est pas analysée. Premier contrôle sur deux petits échantillons : même thème dans 21 cas sur 23 quand les deux en donnent un.
- Le téléchargement de F1 2017 du 09/12/2026 est un **essai exploratoire** (journal des collectes, n° 1) : il sert à découvrir les thèmes, aucun résultat publiable n'en est tiré.
- **Corrections après la première carte de F1 2017 (17/12/2026)** : sur 1,26 million de titres analysés, 80 % des titres qui citent un candidat restaient hors thème. D'où : (1) le thème 18, Probité et affaires judiciaires ; (2) des mots manquants (revenu universel) ; (3) dans un texte tout en minuscules (titres tirés des adresses), les sigles de partis sont cherchés aussi en minuscules ; (4) les personnalités candidates à une primaire ou à un vote de désignation d'un parti pour l'élection, sans être candidates officielles, sont masquées par [PERSONNALITE], liste figée par élection dans `config/lexicons.json` (le nom seul n'est pas masqué quand c'est un mot courant, comme « Poisson ») ; (5) les restes d'apostrophes codées des adresses sont retirés. **Presse** : un article entre aussi dans le corpus A s'il cite un candidat officiel de l'élection, même règle pour tous ; sans cela, la plupart des articles sur les candidats restaient dehors.
- **Comptages de mots dans la presse (09/12/2026)** : on n'a pas le texte des articles, mais GDELT publie, pour chaque article, des comptages de mots par dictionnaire calculés sur le texte entier (colonne GCAM). Seuls quelques dictionnaires sont gardés (liste dans `config/sources.json`) : certains tournent sur le texte français d'origine, d'autres sur la traduction anglaise de GDELT, ce qui sera signalé à chaque résultat. Pour F1 2017, ils sont récupérés par un second passage sur les mêmes fichiers publics. Les mesures analysées seront choisies à l'avance et figées, identiques pour tous les candidats.
- **Consultations de Wikipédia (ajouté le 17/12/2026, décision de l'utilisateur)** : nombre de consultations par jour des pages de Wikipédia en français (API officielle de Wikimedia, gratuite, sans compte, données depuis juillet 2015), pour le groupe d'acteurs « public ». Même mesure pour 2017, 2022 et 2027, et même règle pour tous : page de chaque candidat, de chaque parti, une page par thème choisie avant de regarder les chiffres (liste dans `config/sources.json`), page de l'élection. Les consultations des renvois sont additionnées (une page renommée garde ses anciennes consultations sous l'ancien titre). Robots déclarés exclus. Usages : niveau d'attention du public par thème et par candidat, contrôle des idées météores (un pic dans la presse suivi, ou non, d'un pic de consultations). Limites publiées : l'attention n'est pas l'opinion ; la liste des renvois est celle du jour de la collecte ; un robot non déclaré peut gonfler un pic isolé.
- Pas de source dont la provenance n'est pas vérifiable (agrégateurs tiers, scraping) : uniquement des accès officiels ou des archives publiques documentées.
