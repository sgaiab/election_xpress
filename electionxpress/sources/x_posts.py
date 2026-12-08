"""Module X (posts), prévu pour plus tard : même interface que les autres sources.

À écrire quand l'accès aux données sera décidé (archives 2017/2022, collecte 2027).
Règles déjà fixées par le cadrage (sections 8 et 11) :
- identifiant de compte remplacé dès la lecture par une empreinte HMAC-SHA-256 à clé secrète
  (clé lue dans secrets/, jamais dans le dépôt) ; l'identifiant d'origine n'est jamais stocké ;
- posts supprimés par leur auteur retirés de la base à la collecte suivante ;
- données brutes conservées 12 mois au maximum après la dernière élection analysée ;
- retweets gardés pour la diffusion mais exclus des mesures de contenu ;
- aucun appel payant sans accord explicite de l'utilisateur.
"""

SOURCE_ID = "x"


def read_posts(*_args, **_kwargs):
    raise NotImplementedError("module X pas encore branché (phase 2 du projet)")
