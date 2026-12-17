# Journal des décisions

Principe (décidé par l'utilisateur le 17/12/2026) : **chaque décision est rendue totalement transparente** — ce qui a été décidé, quand, par qui, pourquoi, et ce qui a été écarté. Un **essai** n'est pas une décision : il est signalé comme tel, rien de publiable n'en est tiré, et il peut être abandonné sans autre trace que sa ligne ici.

Règles du journal :

- Une ligne par décision ou par essai ; on ajoute, on n'efface jamais. Une décision annulée ou modifiée reçoit une nouvelle ligne qui renvoie à l'ancienne.
- **Statut** : « décision » (s'applique) ou « essai » (exploratoire, rien de publiable).
- **Qui** : « utilisateur » (idée et décision de l'auteur du projet) ou « utilisateur, sur proposition de Claude » (proposition de l'assistant IA, décidée par l'utilisateur). Une proposition de Claude appliquée dans un brouillon non figé, sans accord explicite, est marquée « Claude, brouillon » et ne vaut pas décision avant validation.
- **Trace** : section du cadrage, fichier de configuration ou commit où la décision est écrite.
- Les décisions encore ouvertes sont listées à la fin.

Lignes reconstituées le 17/12/2026 à partir du cadrage, de l'historique git et des échanges ; les dates sont celles où la décision a été écrite.

| N° | Date | Statut | Qui | Décision | Raison | Écarté | Trace |
|---|---|---|---|---|---|---|---|
| 1 | 07/12/2026 | décision | utilisateur | Sources de la phase 1 : GDELT (fichiers bruts) base presse des trois élections ; RSS pour 2027 ; déclarations des candidats ; Arcom en contrôle seulement | coût quasi nul ; 2017 et 2022 disponibles sans attendre X | Europresse en fouille automatique (interdite, gardé pour vérifications manuelles) ; Common Crawl (zone grise juridique) | cadrage §2, `config/sources.json` |
| 2 | 07/12/2026 | décision | utilisateur | Idées météores : d'abord les repérer, puis retrouver leur source, par groupe (candidats en bloc, presse, public), jamais candidat par candidat | neutralité | traçage candidat par candidat | cadrage §6 quater |
| 3 | 08/12/2026 | décision | utilisateur | Budget : 100 € par mois toutes dépenses comprises, plafonné chez chaque fournisseur | maîtrise des coûts | — | cadrage §12, `fda270e` |
| 4 | 09/12/2026 | décision | utilisateur | Aucune prévision de résultat dans la version politique ; le moteur pourra servir plus tard à la sémantique financière et géopolitique, dans un autre cadre | neutralité ; séparation des usages | prévision électorale | cadrage §10 |
| 5 | 09/12/2026 | décision | utilisateur | Presse GDELT : texte analysé = mots du titre repris dans l'adresse de l'article, même règle pour 2017, 2022 et 2027 | GDELT ne donne pas le titre ; même règle pour tous | téléchargement des pages (texte protégé) | cadrage §13 (brouillon V0.2) |
| 6 | 09/12/2026 | **essai** | utilisateur | Téléchargement de F1 2017 pour découvrir les thèmes | tester la méthode sur des données réelles | — | journal des collectes n° 1 ; aucun résultat publiable |
| 7 | 17/12/2026 | décision | utilisateur | Thèmes 16 Énergie (pétrole, critiques de Total) et 17 Guerres (au moins Palestine et Ukraine) | sujets absents de la liste | — | cadrage §3, `0c64aa3` |
| 8 | 17/12/2026 | décision | utilisateur | Récupérer les comptages de mots GDELT (GCAM) de F1 2017 | mesure du vocabulaire sans lire les articles | — | `0c64aa3`, journal des collectes n° 2 |
| 9 | 17/12/2026 | Claude, brouillon | Claude | Thème 18 Probité et affaires judiciaires ; « revenu universel » dans le thème 2 | 80 % des titres citant un candidat hors thème dans la première carte (essai n° 6) | « colonisation » (ambigu) | `e72affd` ; à valider avant le gel V0.2 |
| 10 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | Masquer les personnalités non candidates des primaires, liste figée par élection | ne pas compter comme candidat un perdant de primaire | liste au cas par cas | `config/lexicons.json`, `e72affd` |
| 11 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | Corpus presse A : mot électoral OU candidat cité | la carte montrait beaucoup de titres sur les candidats sans mot électoral | mot électoral seul | `config/lexicons.json`, `e72affd` |
| 12 | 17/12/2026 | décision | utilisateur | Feuille de route : commencer par la presse, X ensuite | la presse est accessible gratuitement, X est payant dès le départ | ordre du 09/12 (X d'abord) | cadrage §13, `3e55170`, `5ce0501` |
| 13 | 17/12/2026 | décision | utilisateur | Abonnement Claude = outil personnel, hors budget ; crédit API éventuel journalisé | outil de travail de l'auteur | — | cadrage §12 |
| 14 | 17/12/2026 | décision | utilisateur | Collecte RSS 2027 sur le VPS toutes les 10 minutes ; complément depuis le PC pour lefigaro.fr et francetvinfo.fr (refusés depuis le VPS) | les flux ne s'archivent pas | — | journal des collectes n° 3 et 4 |
| 15 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | Source Wikipédia : consultations quotidiennes des pages (groupe « public ») | gratuite, officielle, même mesure pour les trois élections | Google Trends en masse (pas d'API officielle) ; audience des sites (payante, peu fiable) | cadrage, `877bde8` |
| 16 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | Collecter tous les candidats déclarés, sans tri | ce qui n'est pas collecté est perdu | — | `docs/sources_candidats_partis_2027.md` |
| 17 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | Sites des candidats et des partis qui les soutiennent officiellement : flux RSS, sinon plan du site ; usage descriptif seulement ; YouTube reste en V0.5 | trois candidats (Le Pen, Zemmour, Lisnard) sans flux ; couverture inégale entre candidats | comparaison des candidats sur cette source ; YouTube anticipé | `cb1143a`, journal des collectes n° 5 |
| 18 | 17/12/2026 | décision | utilisateur | La parole du président d'un parti (presse, meeting) ne vaut pas soutien officiel du parti (cas UDR / Le Pen) | même exigence pour tous | — | `1e88d11` |
| 19 | 17/12/2026 | décision | utilisateur | Règle générale : on ne se fonde que sur des déclarations officielles, vues à leur source | défendable face à un contradicteur | presse, Wikipédia, agrégateurs comme preuve | cadrage §9 ter, `3360644` |
| 20 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | Aucun contournement d'un refus d'accès, ni directement ni par un intermédiaire (lecteur de flux, service qui fabrique des flux, agrégateur) ; seule voie, l'autorisation écrite | règles propres et vérifiables ; exception de fouille de textes et opposition des ayants droit | lecteur de flux pour Les Échos, Le Point, Marianne, Sud Ouest, La Voix du Nord | cadrage §10, `b1b6c09` |
| 21 | 17/12/2026 | décision | utilisateur, sur proposition de Claude | GDELT base presse des trois élections ; RSS complément 2027 (35 médias sur 40) ; analyse RSS restreinte aux 35 médias ou couverture publiée | aucun média ne doit peser moins sans que ce soit dit | — | cadrage §13, `2745474` |
| 22 | 17/12/2026 | décision | utilisateur | Transparence totale des décisions, distinguées des essais ; ce journal | permettre à tout contradicteur de suivre chaque choix | — | cadrage §9 bis, point 8 |
| 23 | 17/12/2026 | Claude, brouillon | Claude | Liste provisoire des candidats 2027 (`config/lexicons.json`) : 16 candidats dont la déclaration est vue sur une source officielle, preuve notée pour chacun ; 19 en attente de preuve ; 3 conflits (Bertrand, que son propre parti dit non encore déclaré ; Cazeneuve ; Lassalle) ; candidats battus à la primaire « Choisir 2027 » masqués comme personnalités | application du §9 ter ; franceinfo (37) et Wikipédia (29) ne concordent pas | prendre la liste d'un média ou de Wikipédia telle quelle | `config/lexicons.json` ; à valider par l'utilisateur |
| 24 | 17/12/2026 | décision | utilisateur | Valide la règle du n° 23 : la liste des candidats 2027 est **mise à jour en continu selon les déclarations officielles** — ajout d'un candidat dès que sa déclaration est vue à la source, retrait dès sa déclaration officielle de retrait, chaque changement daté, avec sa preuve, sans réécrire le passé. Le gel fige la règle, pas la liste. | la liste évolue jusqu'au dépôt des parrainages ; même règle pour tous | liste figée à une date ; liste reprise d'un média | `config/lexicons.json` (`_candidates_2027`), cadrage §9 ter |
| 25 | 17/12/2026 | décision | utilisateur | Application de la règle des listes vivantes (n° 24) : ajout de Teddy Riner (vidéo « Je suis candidat… » du 09/11/2026 sur sa chaîne) et de Dominique de Villepin (parrainages pour sa candidature sur le site de La France humaniste) ; Florian Philippot passe en conflit (son parti appelle à une primaire souverainiste début janvier 2027) ; 16 restent en attente | recherche des preuves demandée par l'utilisateur | reprendre les listes de presse | `config/lexicons.json` (historique) |
| 26 | 17/12/2026 | décision | utilisateur | Les déclarations structurantes (candidature, soutien, retrait) ne sont retenues que si elles figurent sur le site du parti ou sur le site de campagne ; réseaux sociaux, vidéos et interviews ne servent que d'indice. Appliqué : Teddy Riner repasse en attente ; preuve de Zemmour prise sur ericzemmour.fr | un compte de réseau social peut être renié par son titulaire ; un site a un directeur de publication responsable | compte officiel sur un réseau social comme preuve ; déclaration filmée comme preuve (proposées par Claude) | cadrage §9 ter, `config/lexicons.json` |

## Décisions ouvertes

- N'analyser que les candidats de la liste officielle du Conseil constitutionnel (proposition de Claude, en attente).
- Analyse RSS de 2027 : restreinte aux 35 médias ou couverture publiée (n° 21), à choisir avant le gel V0.2.
- Liste des pages Wikipédia par thème (brouillon de Claude dans `config/sources.json`), à valider avant le gel.
- Thème 18 et ajouts au thème 2 (n° 9), à valider avant le gel V0.2.
- Les 17 candidats 2027 en attente de preuve (n° 23, 25 et 26) : à revoir avant le 03/01/2027, puis en continu (n° 24).
- Candidats déclarés puis retirés hors primaire (Autain, Ruffin, Tondelier…) : masqués comme personnalités ou non.
- Analyse des comptes X (V0.3) : attribuer le contenu au compte, pas à la personne (« le compte officiel de X a publié ») — proposition de Claude, non encore validée.
