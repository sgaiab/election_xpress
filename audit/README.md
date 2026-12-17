# Dossier d'audit election_xpress

Ouvert le 08/12/2026, **avant toute collecte**. Règles : section 9 bis du [cadrage](../docs/cadrage.md).

But : permettre à n'importe quel contradicteur de vérifier qu'un résultat publié découle de règles écrites avant, appliquées à l'identique à tous, sur des données non retouchées.

Règle d'or : on ajoute des lignes, on n'efface jamais. Une erreur se corrige par une nouvelle ligne qui renvoie à l'ancienne.

| Fichier | Contenu | Quand le remplir |
|---|---|---|
| `01_versions_protocole.md` | Chaque version figée du protocole et de la configuration : date, empreinte, raison, horodatage externe | À chaque `figer` |
| `02_journal_collectes.md` | Chaque collecte : date, source, requête, période, volume, empreinte des fichiers bruts | À chaque ingestion |
| `03_decisions_ia.md` | Format du journal des décisions de l'IA, versions des modèles et des instructions, tests de stabilité | Avant le premier classement par IA |
| `04_validation_manuelle.md` | Échantillons tirés au hasard, classement à l'aveugle, accord avec l'automatique | À chaque campagne de vérification |
| `05_neutralite.md` | Tests de symétrie, vérité de terrain, analyses de sensibilité | Avant chaque publication de résultats |
| `06_journal_erreurs.md` | Erreurs trouvées, impact, correction (public) | Dès qu'une erreur est trouvée |
| `07_registre_rgpd.md` | Registre des traitements de données personnelles | Avant la première collecte, puis à chaque changement |
| `08_publications.md` | Chaque publication : date, lien, résultats cités, empreintes, page de méthode | À chaque post de résultats |
| `09_journal_decisions.md` | Chaque décision (quoi, quand, qui, pourquoi, ce qui est écarté, trace) et chaque essai, signalé comme tel ; décisions ouvertes | À chaque décision ou essai |
