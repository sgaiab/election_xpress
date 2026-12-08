# Registre des traitements (RGPD)

> Modèle simplifié, à faire relire. Ce n'est pas un avis juridique.

| Champ | Contenu |
|---|---|
| Responsable | l'utilisateur, projet personnel de recherche |
| Finalité | analyse sémantique descriptive des campagnes présidentielles 2017, 2022, 2027 ; aucune prédiction, aucun profilage individuel |
| Base légale | intérêt légitime (recherche descriptive sur le débat public) ; pour les opinions politiques : messages rendus publics par leurs auteurs, et garanties propres à la recherche (minimisation, pseudonymisation, agrégation) |
| Données collectées | posts publics (texte, date, compteurs) ; identifiant de compte remplacé par une **empreinte à clé secrète (HMAC-SHA-256)** dès la collecte, l'identifiant d'origine n'étant jamais stocké ; nom conservé seulement pour les acteurs publics de premier plan |
| Clé de l'empreinte | conservée uniquement sur le poste de l'utilisateur, hors du dépôt (`secrets/`, exclu par `.gitignore` et refusé par le contrôle de sécurité) ; détruite en même temps que les données brutes, ce qui rend les empreintes restantes impossibles à relier à un compte |
| Données sensibles | opinions politiques : classées **par message ou par réaction**, jamais rattachées à un compte ; aucun compte n'est lu pour en déduire une opinion (qualification manuelle des comptes météores limitée à des critères de comportement) |
| Personnes concernées | auteurs de posts publics entrant dans les corpus |
| Sources | X (échantillons, API), GDELT (métadonnées d'articles), flux RSS des médias, déclarations publiques |
| Destinataires | personne ; publication de résultats agrégés uniquement, sans citation exacte d'un compte ordinaire |
| Durée de conservation | données brutes (textes, empreintes, compteurs par post) : **12 mois au maximum après le second tour de la dernière élection analysée**, soit au plus tard le **02/05/2028** pour 2027. **Engagement : suppression anticipée** si le projet est abandonné ou si les données ne sont plus nécessaires avant ce terme. Ensuite, seuls les agrégats publiés sont conservés |
| Suppression à la source | un post supprimé par son auteur est supprimé de la base à la collecte suivante (également exigé par les conditions de l'API X) |
| Information des personnes | notice publique sur la page de méthode (données collectées, finalité, durée, contact) ; information individuelle impossible (effort disproportionné) |
| Sécurité | stockage local, accès limité à l'utilisateur ; données brutes jamais publiées ; contrôle de sécurité automatique avant tout envoi vers le dépôt public |
| Droits des personnes | accès, opposition, effacement : contact indiqué sur la page de méthode |
| Analyse d'impact (AIPD) | à rédiger avant la première collecte X (données sensibles à grande échelle issues d'un réseau social) |

## Suppressions effectuées
| Date | Données supprimées | Raison (terme atteint, abandon, plus nécessaires) | Méthode |
|---|---|---|---|

## Historique des changements
| Date | Changement | Raison |
|---|---|---|
| 08/12/2026 | création du registre | ouverture du dossier d'audit |
| 08/12/2026 | durée de conservation (12 mois max, suppression anticipée), empreinte HMAC, suppression à la source, notice, AIPD | décision de l'utilisateur avant la première collecte |
