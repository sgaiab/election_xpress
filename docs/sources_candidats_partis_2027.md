# Sites des candidats et des partis qui les soutiennent (2027) — brouillon de travail

> **Notes de travail, gardées pour la traçabilité.** Certaines lignes ci-dessous sont dépassées. L'état en vigueur (candidats, soutiens, sites officiels et pourquoi) est dans le [registre des preuves](registre_preuves.md), généré depuis la configuration ; la règle est la [hiérarchie des sources](hierarchie_sources.md).

État au 17/12/2026, reconstitué à partir de deux pages publiques (Wikipédia « Élection présidentielle française de 2027 », modifiée le 17/12/2026 ; Toute l'Europe, mise à jour du 14/12/2026). **Rien n'est encore vérifié à la source** (déclaration ou communiqué du parti) : chaque ligne devra porter son lien avant le gel de V0.1-collecte.

## Règle (version du 17/12/2026, décision de l'utilisateur, à figer dans V0.1-collecte)

- Le site de campagne de chaque **candidat déclaré**, ajouté à la date de sa déclaration.
- Le site de chaque **parti qui a officiellement déclaré son soutien** à un candidat (décision de ses instances ou communiqué public du parti ; pas une déclaration individuelle d'un membre), ajouté à la date de ce soutien. Le parti du candidat compte.
- Retrait ou changement de soutien : le flux est rattaché au nouveau candidat, ou retiré, à la date du changement ; le passé n'est pas réécrit.
- Liste publiée et datée, avec la source de chaque déclaration et de chaque soutien.
- Flux RSS du site ; à défaut, **plan du site (sitemap.xml)** publié pour les robots. Ni l'un ni l'autre : pas de collecte (aucune aspiration de pages, aucune protection contournée). La couverture de chaque candidat est publiée.
- Décidé : on collecte **tous les candidats déclarés**, sans tri. Proposition encore ouverte : **seuls les candidats de la liste officielle du Conseil constitutionnel** (mi-mars 2027) entrent dans les analyses, même règle pour tous.
- Biais constaté : un candidat soutenu par plusieurs partis a plus de flux, et certains candidats ne publient rien sur leur site. Cette partie est donc **descriptive seulement** : ni comparaison des candidats, ni datation de l'origine d'une idée (voir « Règle retenue » plus bas).

## Candidats déclarés (29 sur Wikipédia, 3 de plus sur Toute l'Europe)

Les dates suivies de « ? » sont incertaines ou divergentes entre les deux pages.

| Candidat | Parti | Déclaration | Soutiens officiels relevés (à vérifier) |
|---|---|---|---|
| Nathalie Arthaud | Lutte ouvrière | 08/12/2025 | — |
| François Asselineau | UPR | intention 31/08/2023 | — |
| Gabriel Attal | Renaissance | 22/05/2026 | — |
| Delphine Batho | Génération écologie | 25/11/2025 | — |
| Olivier Becht | « Extrême centre » | 24/09/2026 | — |
| Xavier Bertrand | Nous France / LR | 03/02/2024 ou annonce d'officialisation fin 2026 ? | — |
| Juan Branco | Les Ruches | ? (Toute l'Europe seulement) | — |
| Bernard Cazeneuve | La Convention | ? (Toute l'Europe seulement) | — |
| Nicolas Dupont-Aignan | Debout la France | 19/09/2026 | — |
| Sylvain Durif | Elvita | 23/08/2026 (Wikipédia seulement) | — |
| Clara Egger | Solution démocratique | ? (Toute l'Europe seulement) | — |
| Raphaël Glucksmann | Place publique | primaire « Choisir 2027 » gagnée le 11/10/2026 | PS, GRS (primaire commune) ; « Écologistes et démocrates » ? |
| Anasse Kazib | Révolution permanente | 01/06/2026 | — |
| Selma Labib | NPA-Révolutionnaires | 17/06/2026 | — |
| Francis Lalanne | « Front antirépublicain » ? | 19/08/2026 | Collectif France Libre ? |
| Marine Le Pen | Rassemblement national | 07/07/2026 (pourvoi en cassation en cours) | Identité-Libertés, UDR ? |
| David Lisnard | Nouvelle Énergie | 31/03/2026 | Les Centristes ? |
| Mira Markovic | Parti animaliste | 02/10/2026 | — |
| Benoît Mathieu | sans étiquette | 30/03/2026 | — |
| Jean-Luc Mélenchon | La France insoumise | 03/05/2026 | Génération.s et L'Après (novembre), Les Écologistes (vote des adhérents 10-13/12/2026) ; jusqu'à 17 organisations selon Wikipédia, liste divergente |
| Antoine Mikolajczak | Équinoxe | 27/06/2026 | — |
| Manolo Mlekuz | Trajectoire | début 2026 ? | — |
| Édouard Philippe | Horizons | septembre 2024 | Écologie positive ? |
| Florian Philippot | Les Patriotes | 09/05/2026 | — |
| Gilles Platret | divers droite | 08/10/2026 | — |
| Natacha Polony | sans étiquette | 14/10/2026 | MRC, Refondation républicaine, République souveraine, La France républicaine et solidaire ? |
| Bruno Retailleau | Les Républicains | désigné par les adhérents LR le 19/04/2026 | LR |
| Teddy Riner | sans étiquette | 09/11/2026 | — |
| Erwan Rohou | Mouvement écologiste indépendant | septembre 2026 | — |
| Fabien Roussel | PCF | désigné le 06/09/2026 | — |
| Dominique de Villepin | La France humaniste | 20/11/2026 | — |
| Éric Zemmour | Reconquête | 17/09 ou 10/11/2026 ? | — |

Retraits relevés : Marine Tondelier (Les Écologistes, 13/12/2026), François Ruffin (21/11/2026), Lydie Massard (09/09/2026), Karim Bouamrane (03/12/2026, soutient Glucksmann). Aucune primaire de la droite n'est datée à ce jour.

## Méthode

1. Vérifier chaque déclaration et chaque soutien à sa source (lien vers la déclaration ou le communiqué).
2. Relever le site de campagne de chaque candidat et le site de chaque parti.
3. Chercher leur flux RSS (adresse publiée sur le site, ou adresse standard du logiciel du site), sinon leur plan du site.
4. Publier la couverture : nombre de candidats couverts, et nombre de sources par candidat.

## Flux RSS des partis (vérifiés le 17/12/2026)

Recherche : lien de flux publié dans la page d'accueil, sinon adresses standard (`/feed`, `/rss.xml`…). Aucun contournement (un site qui exige JavaScript ou refuse l'accès est noté tel quel).

| Parti | Candidat soutenu | Flux | État |
|---|---|---|---|
| Lutte ouvrière | Arthaud | https://lutte-ouvriere.org/xml/rss/actualite.xml | actif |
| UPR | Asselineau | https://upr.fr/feed.xml | actif |
| Renaissance | Attal | — | **pas de flux** |
| Génération écologie (site devenu alice-ecologie.fr) | Batho | https://alice-ecologie.fr/feed/ | dernier élément 31/08/2026 |
| Debout la France | Dupont-Aignan | https://www.debout-la-france.fr/feed/ | actif |
| Place publique | Glucksmann | https://www.place-publique.eu/rss.xml | actif |
| Parti socialiste | Glucksmann | https://parti-socialiste.fr/feed/ | actif |
| GRS | Glucksmann | https://g-r-s.fr/feed/ | actif |
| Révolution permanente | Kazib | https://www.revolutionpermanente.fr/spip.php?page=backend | actif |
| NPA-Révolutionnaires | Labib | https://npa-revolutionnaires.org/rss.xml | actif |
| Rassemblement national | Le Pen | — | **pas de flux ; le site exige JavaScript** |
| Identité-Libertés | Le Pen ? | https://identite-libertes.fr/feed/ | 1 élément, 2024 |
| UDR | Le Pen ? | — | adresse à trouver |
| Nouvelle Énergie | Lisnard | — | adresse à trouver |
| Les Centristes | Lisnard ? | — | adresse à trouver |
| Parti animaliste | Markovic | https://parti-animaliste.fr/feed | actif |
| La France insoumise | Mélenchon | https://lafranceinsoumise.fr/feed/ | actif |
| Génération.s | Mélenchon | https://www.generation-s.fr/feed/ | actif |
| L'Après | Mélenchon | https://www.lapres.fr/feed/ | 1 élément, 2020 |
| Les Écologistes | Mélenchon | http://www.lesecologistes.fr/rss.xml | actif |
| Parti de gauche | Mélenchon | https://www.lepartidegauche.fr/feed/ | actif |
| Équinoxe | Mikolajczak | — | adresse à trouver |
| Horizons | Philippe | — | **pas de flux** |
| Écologie positive | Philippe ? | https://ecologie-positive.fr/feed/ | dernier élément 10/02/2026 |
| Les Patriotes | Philippot | https://les-patriotes.fr/feed/ | actif |
| MRC | Polony ? | http://feeds.feedburner.com/mouvementrepublicainetcitoyen | dernier élément 30/03/2026 |
| Refondation républicaine, République souveraine | Polony ? | — | adresse à trouver |
| Les Républicains | Retailleau | https://republicains.fr/feed/ | actif |
| PCF | Roussel | https://www.pcf.fr/rss.xml | actif |
| Reconquête | Zemmour | — | **pas de flux** |
| Mouvement écologiste indépendant | Rohou | https://www.mei-fr.org/feed/ | dernier élément 2023 |
| Nous France | Bertrand | https://www.nousfrance.fr/feed/ | actif |
| La France humaniste | Villepin | https://lafrancehumaniste.fr/rss.xml | actif |
| Les Ruches, La Convention, Solution démocratique | Branco, Cazeneuve, Egger | — | pas de flux ou adresse à trouver |

**Constat** : les partis de quatre des principaux candidats (Renaissance, Rassemblement national, Horizons, Reconquête) n'ont pas de flux utilisable, alors que ceux de Mélenchon, Glucksmann, Roussel et Retailleau en ont. La couverture par les flux des partis est donc **déséquilibrée** ; les sites de campagne des candidats restent à vérifier.

## Sites de campagne des candidats (vérifiés le 17/12/2026)

Origine de l'adresse : **(s)** le site se présente lui-même comme site officiel de campagne ; **(a)** adresse citée par un site de synthèse non officiel ; **(d)** adresse devinée (nom du candidat), dont il faut confirmer qu'elle appartient bien au candidat avant toute collecte.

| Candidat | Site | Flux | État |
|---|---|---|---|
| Attal | attalpresident.fr (s) | https://attalpresident.fr/flux/actualites.xml | actif, 148 éléments |
| Le Pen | marinelepen.com (s) | — | **pas de flux** |
| Mélenchon | melenchon2027.fr (a) | https://melenchon2027.fr/feed/ | actif |
| Philippe | edouardphilippe.fr (d) | https://www.edouardphilippe.fr/actualites/feed.xml | actif |
| Dupont-Aignan | dupontaignan.fr (d) | https://www.dupontaignan.fr/feed/ | actif |
| Batho | delphinebatho.fr (d) | https://www.delphinebatho.fr/feed/ | actif |
| Villepin | dominiquedevillepin.fr (d) | https://www.dominiquedevillepin.fr/feed | dernier élément 01/04/2026 |
| Branco | juanbranco.fr (d) | http://www.juanbranco.fr/rss | dernier élément 23/11/2025 |
| Asselineau | renvoie vers upr.fr | flux de l'UPR | actif |
| Zemmour | ericzemmour.fr (a) | — | **pas de flux** |
| Lisnard | unenouvelleenergie.fr (a) | — | **pas de flux** |
| Polony | npolony.fr (a) | — | pas de flux |
| Bertrand, Cazeneuve, Arthaud, Riner, Glucksmann (glucksmann2027.fr (d)) | — | — | site sans flux, ou propriétaire non confirmé |
| Retailleau, Roussel, Becht | — | — | site injoignable (délai dépassé ou connexion refusée) ; à refaire |
| Philippot, Egger | — | — | adresse devinée inexistante ; à trouver |

### Bilan croisé (site du candidat OU d'un parti soutien), principaux candidats

- **Couverts** : Attal (son site), Philippe (son site), Mélenchon (son site + 5 partis), Glucksmann (3 partis), Retailleau (LR), Roussel (PCF).
- **Sans flux RSS** : Le Pen, Zemmour, Lisnard. Le Pen et Lisnard sont couverts par le plan de leur site ; Zemmour ne publie pas d'actualités sur son site (voir plus bas).

Le déséquilibre est réduit par les sites des candidats, mais il reste : trois candidats importants, tous à droite, n'ont pas de flux RSS. **Décidé** : on collecte tous les flux trouvés, mais cette source ne sert **ni à comparer les candidats ni à dater l'origine d'une idée** ; elle reste un complément descriptif, limite publiée. Le traçage par candidat s'appuie sur des sources qui couvrent tout le monde de la même façon (vie-publique.fr, puis comptes X officiels, puis YouTube en V0.5).

## Couvrir Le Pen, Zemmour et Lisnard sans contourner de protection (17/12/2026)

Demande de l'utilisateur : impossible de laisser ces trois candidats hors champ. Porte d'entrée retenue : le **plan du site (sitemap.xml)**, fichier publié par le site pour les robots, déclaré dans robots.txt ou à l'adresse standard ; robots.txt respecté, aucune protection contournée.

- **Le Pen** : https://marinelepen.com/sitemap.xml liste les pages `/actualites/…` (discours, communiqués, propositions). Pas de date dans le plan : titre tiré de l'adresse (même règle que GDELT) ; date = premier jour où l'adresse est vue. Les pages déjà présentes au premier passage sont marquées « antérieures au début de la collecte » et ne servent à aucune datation.
- **Lisnard** : https://www.unenouvelleenergie.fr/posts-sitemap.xml, 1 808 articles avec date de modification.
- **Zemmour** : ericzemmour.fr ne publie aucune actualité (plan du site : pages fixes seulement : dons, adhésion…), et les « actualités » du site de Reconquête renvoient vers ses vidéos YouTube. **Ce n'est pas un trou de collecte mais un fait, noté tel quel** : « ne publie pas sur son site, communique par vidéo ».
- **RN** : pas de plan, et le site exige JavaScript : on n'y touche pas (le site de campagne de Le Pen suffit).

## Règle retenue (décision de l'utilisateur, 17/12/2026)

- **Partie « sites » (collecte dès maintenant)** : pour chaque candidat déclaré, le flux RSS de son site et de ses partis soutiens déclarés ; à défaut de flux, leur plan du site. Seuls titres, dates et liens sont gardés.
- **Usage** : descriptif seulement. Cette partie ne sert ni à comparer les candidats ni à dater l'origine d'une idée, puisque certains candidats ne publient rien sur leur site. Limite publiée.
- **YouTube reste en V0.5**, comme prévu par la feuille de route. Rien n'est perdu à attendre : les vidéos restent sur les chaînes avec leur date, et l'API officielle de YouTube (quota gratuit à vérifier le moment venu) permettra de lister tout l'historique d'une chaîne, 2017 et 2022 compris. Seule perte possible : les vidéos supprimées entre-temps (limite publiée, la même pour tous). La règle de choix des chaînes officielles sera fixée en V0.5.
- Chaîne déjà repérée pour mémoire : Zemmour, @EricZemmourOff (UCjTbZBXEw-gplUAnMXLYHpg).

## Reste à faire

- Confirmer les adresses devinées (d) avant collecte ; refaire Retailleau, Roussel, Becht ; trouver Philippot, Egger et les partis sans adresse.
- Vérifier chaque soutien de parti à sa source.
- Étendre le collecteur RSS aux plans de site (titre tiré de l'adresse, marquage des pages antérieures).

## Liste collectée au 17/12/2026 (28 sources, `config/sources.json`, section `sites_politiques`)

- **Sites des candidats (10)** : Attal, Le Pen (plan), Mélenchon, Philippe, Retailleau (avecretailleau.fr), Glucksmann (glucks2027.fr, plan), Dupont-Aignan, Batho, Villepin, Polony (plan, `/actualites/` seulement : plus de 5 000 pages `/cahier/` sont des contributions de visiteurs).
- **Partis des candidats (18)** : Nouvelle Énergie (plan), LO, UPR, Renaissance (plan), Génération écologie, DLF, Place publique, Révolution permanente, NPA-R, Parti animaliste, LFI, Horizons (plan), Les Patriotes, LR, PCF, MEI, Nous France, La France humaniste.
- **Exclu** : glucksmann2027.fr, **site parodique** (recette de quiche présentée comme un programme) — l'adresse devinée aurait été collectée sans vérification.
- **En attente** (détail dans `sites_politiques._en_attente`) : partis soutiens non vérifiés à la source ; adresses où le nom du candidat n'apparaît pas (Bertrand, Cazeneuve, Riner, Branco) ; sites injoignables (Roussel, Becht) ; candidats sans site trouvé.
- Lecture robuste : flux de republicains.fr mal formé (préfixe `media:` non déclaré) et plan de Nouvelle Énergie parfois tronqué ; réparés à la lecture, avec un avertissement dans le manifeste.
- Franceinfo annonce désormais 37 candidats déclarés (notre liste : 32) : à rapprocher.

## Contrôle des textes destinés aux IA (17/12/2026, demande de l'utilisateur)

Recherche, sur les 28 sources : textes cachés (styles masqués, commentaires HTML, balises méta), formules d'instruction adressées à une IA (« ignore les instructions », « si tu es une IA », « system prompt »…), fichiers `llms.txt` et `ai.txt`, règles pour robots d'IA dans `robots.txt`. Pages lues : accueil, flux ou plan, `llms.txt`, `robots.txt` (pas toutes les pages ; contenu produit par JavaScript non vu).

- **Aucune instruction cachée trouvée.**
- **12 sites publient un `llms.txt`** (présentation destinée aux IA) : Attal, Mélenchon, Philippe, Retailleau, Dupont-Aignan, Polony, Nouvelle Énergie, Renaissance, LR, PCF, Nous France, La France humaniste. Contenu descriptif (identité, programme, liens) ; certains générés automatiquement par une extension WordPress.
- **Renaissance** : commentaires dans son plan de site classant les pages selon leur « valeur pour les LLM ». Optimisation pour les moteurs de réponse, pas une instruction.
- **Nouvelle Énergie** : fichier public « Consignes pour les assistants IA » (consignes-ia-nouvelle-energie.md), à joindre par les soutiens à une conversation avec une IA pour produire des contenus de soutien conformes à sa charte (mention « non officiel », pas de deepfake, pas d'achat d'audience). Visible, pas caché.
- **6 sites bloquent des robots d'IA** dans `robots.txt` (GPTBot, ClaudeBot…) : Attal, Retailleau, Polony, Nouvelle Énergie, Renaissance, Révolution permanente. Notre collecteur s'identifie sous son propre nom et ne lit que flux et plans.

Conséquence pour la suite : si une IA sert un jour au classement, les titres et résumés de ces sites sont des données, jamais des consignes ; refaire ce contrôle avant chaque gel et à chaque ajout de source.

## Vérification des soutiens de partis (17/12/2026)

Règle appliquée : un parti soutien n'entre qu'avec une preuve **sur son propre site** (décision de ses instances ou communiqué) ; un article de presse ou une déclaration individuelle ne suffit pas. La preuve est notée dans `config/sources.json` (champ « soutien »).

| Candidat | Parti | Preuve sur le site du parti | Décision |
|---|---|---|---|
| Glucksmann | Parti socialiste | primaire « Choisir 2027 » organisée par le PS (11/10/2026) ; le site fait campagne pour lui | **collecté** |
| Glucksmann | GRS | communiqué du 11/10/2026 « Raphaël Glucksmann désigné, nous respecterons nos engagements » | **collecté** |
| Mélenchon | Génération.s | communiqué du 23/11/2026, vote des adhérents | **collecté** |
| Mélenchon | Les Écologistes | communiqué du 13/12/2026, vote des adhérents sur l'accord de coalition | **collecté** |
| Lisnard | Le Nouveau Centre (ex-Les Centristes, site lenouveaucentre.fr) | décision du Comité exécutif du 15/12/2026, communiqué du 16/12 | **collecté** |
| Polony | République souveraine | page « République souveraine soutient Natacha Polony » (08/10/2026) | **collecté** (plan du site) |
| Mélenchon | L'Après, Parti de gauche | rien trouvé (site de L'Après à l'arrêt depuis 2020) | en attente |
| Le Pen | UDR | soutien annoncé par son président Éric Ciotti (15/08 et 05/09/2026, presse) ; aucune décision ni communiqué sur udr.fr | en attente — **tranché par l'utilisateur (17/12/2026)** : la parole du président ne vaut pas décision du parti ; on attend une décision des instances ou un communiqué |
| Le Pen | Identité-Libertés | rien trouvé | en attente |
| Philippe | Écologie positive | rien trouvé | en attente |
| Polony | MRC, Refondation républicaine | site du MRC sans recherche possible ; site de RR injoignable (communiqué du 05/11/2026 cité par Wikipédia, non vu) | en attente |

Total collecté : 34 sources (10 sites de candidats, 18 partis de candidats, 6 partis soutiens). Essai : 34 lues, 0 échec.

## Liste provisoire des candidats 2027 (17/12/2026)

Écrite dans `config/lexicons.json` (`masking.candidates.2027` et `masking._candidates_2027`), non figée : 16 candidats avec preuve officielle notée, 19 en attente, 3 conflits, retraits. Franceinfo (37 noms au 03/12/2026) et Wikipédia (29) servent à trouver, pas à prouver. Point notable : Xavier Bertrand, « déclaré » selon Wikipédia, est présenté par le site de son propre parti comme attendant son heure pour se déclarer.
