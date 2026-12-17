# Sites des candidats et des partis qui les soutiennent (2027) — brouillon de travail

État au 17/12/2026, reconstitué à partir de deux pages publiques (Wikipédia « Élection présidentielle française de 2027 », modifiée le 17/12/2026 ; Toute l'Europe, mise à jour du 14/12/2026). **Rien n'est encore vérifié à la source** (déclaration ou communiqué du parti) : chaque ligne devra porter son lien avant le gel de V0.1-collecte.

## Règle (version du 17/12/2026, décision de l'utilisateur, à figer dans V0.1-collecte)

- Le site de campagne de chaque **candidat déclaré**, ajouté à la date de sa déclaration.
- Le site de chaque **parti qui a officiellement déclaré son soutien** à un candidat (décision de ses instances ou communiqué public du parti ; pas une déclaration individuelle d'un membre), ajouté à la date de ce soutien. Le parti du candidat compte.
- Retrait ou changement de soutien : le flux est rattaché au nouveau candidat, ou retiré, à la date du changement ; le passé n'est pas réécrit.
- Liste publiée et datée, avec la source de chaque déclaration et de chaque soutien.
- **Pas de flux RSS publié, pas de collecte** (aucune aspiration de site) ; la couverture de chaque candidat est publiée.
- Proposition : on collecte tous les candidats déclarés ; **seuls les candidats de la liste officielle du Conseil constitutionnel** (mi-mars 2027) entrent dans les analyses, même règle pour tous.
- Biais à contrôler : un candidat soutenu par plusieurs partis a plus de flux. Pour le traçage des idées météores, la date retenue est la première parmi tous les sites d'un même candidat ; contrôle de sensibilité avec le seul site du candidat et celui de son parti.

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

## Reste à faire

1. Vérifier chaque déclaration et chaque soutien à sa source (lien vers la déclaration ou le communiqué).
2. Relever le site de campagne de chaque candidat et le site de chaque parti.
3. Chercher leur flux RSS (adresse publiée sur le site, ou adresse standard du logiciel du site) ; noter « pas de flux » sinon.
4. Publier la couverture : nombre de candidats avec au moins un flux, et nombre de flux par candidat.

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
