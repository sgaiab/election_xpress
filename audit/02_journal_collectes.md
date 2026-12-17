# Journal des collectes

Les fichiers bruts ne sont jamais modifiés. Chaque résultat publié cite les collectes qu'il utilise.

Budget : 100 € par mois au maximum, toutes dépenses comprises (cadrage, section 12).

| N° | Date | Source | Requête / fichiers | Période couverte | Volume | Coût | Cumul du mois | Empreinte des fichiers bruts | Version du protocole |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 09/12/2026 | GDELT GKG 2.1, flux traduit (archive publique, sans clé ni compte) | `https://data.gdeltproject.org/gdeltv2/AAAAMMJJhhmmss.translation.gkg.csv.zip`, un fichier par quart d'heure ; lignes gardées : langue source française (`srclc:fra`) ; commande `python -m electionxpress.collecte_gdelt --election 2017 --fenetre F1` | 2017 F1 (08/01 → 08/03/2017), 5 760 fichiers | estimé ~97 Go lus, ~1,5 Go d'extrait gardé (chiffres réels à reporter en fin de collecte) | 0 € | 0 € | SHA-256 et taille de chaque fichier brut dans `donnees/gdelt/2017/F1/manifeste.jsonl` ; fichiers bruts non conservés localement, toujours disponibles à leur adresse publique | **Aucune : essai exploratoire** hors protocole figé (V0.1), pour découvrir les thèmes ; aucun résultat publiable n'en sera tiré |
| 2 | 09/12/2026 | GDELT GKG 2.1, flux traduit, second passage (mêmes fichiers publics que n° 1) | mêmes adresses que n° 1 ; on ne garde que les comptages de mots par dictionnaire (colonne GCAM) listés dans `config/sources.json` (`gdelt.gcam_garder`), dans `AAAAMMJJ.fr.gcam.csv` ; commande `py -3 -m electionxpress.collecte_gdelt --election 2017 --fenetre F1 --gcam-seul` | 2017 F1 (08/01 → 08/03/2017), 5 760 fichiers | en cours ; chiffres réels en complément ci-dessous | 0 € | 0 € | `donnees/gdelt/2017/F1/manifeste_gcam.jsonl` : SHA-256 de chaque fichier, et pour chacun, identique ou non à celui de la collecte n° 1 | **Aucune : essai exploratoire**, comme n° 1 |

## Compléments (ajoutés après coup, sans modifier les lignes ci-dessus)

- **N° 1, chiffres réels (09/12/2026)** : collecte du 09/12/2026, 13 h 17 → 18 h 04 UTC. 5 754 fichiers lus (95,36 Go, 27 620 902 lignes toutes langues) ; 6 quarts d'heure absents chez GDELT (erreur 404) : 12/01/2017 09 h 00 et 13 h 00, 15/01 19 h 15, 26/01 08 h 45 et 10 h 45, 16/02 17 h 30. Gardé : 1 533 758 lignes en français, 60 fichiers par jour, 3,1 Go. Empreinte SHA-256 du manifeste : `daddb44f33a4ed995d2c9976223e6a51d67434b0b4344c2ae3252db6ed727958`. L'estimation de la ligne n° 1 (~1,5 Go gardé) était trop basse.
- **N° 2, chiffres réels (10/12/2026)** : second passage du 09/12/2026 18 h 04 au 10/12/2026 02 h 00 UTC. Mêmes 5 754 fichiers lus (95,36 Go) et mêmes 6 absents que n° 1. **Les 5 754 fichiers sont identiques, octet pour octet, à ceux de la collecte n° 1** (empreintes SHA-256 égales). 1 533 758 lignes de comptages gardées (une par article en français), 60 fichiers par jour, 1,1 Go. Empreinte SHA-256 du manifeste : `0e6ba28a1139ce2503cb92eee6a5fac3c0b1b961d9fde6cac0f09ef5d182e852`.
