"""Registre public des preuves (2027), généré depuis la configuration.

Tout ce qui fonde une liste est exposé à la critique : candidats retenus et leur preuve,
candidats écartés et ce qui a été vu à leur sujet, sites tenus pour officiels et pourquoi,
soutiens de partis et leur preuve. Hiérarchie : docs/hierarchie_sources.md.

    py -3 -m electionxpress.registre_preuves      (écrit docs/registre_preuves.md)
"""
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "docs" / "registre_preuves.md"
DEPOT = "https://github.com/sgaiab/election_xpress"


def _cell(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def build(lex, src):
    k = lex["masking"]["_candidates_2027"]
    sp = src["sites_politiques"]
    flux = sp["flux"]
    preuves = k["preuves"]
    indices = k.get("indices_rang3", {})
    attente = [n for n in k["en_attente"]["noms"] if n not in indices]
    o = []
    w = o.append
    w("# Registre des preuves — présidentielle 2027")
    w("")
    w("Généré depuis `config/lexicons.json` et `config/sources.json` par `electionxpress/registre_preuves.py` : "
      "ne pas modifier à la main. Règle appliquée : [hiérarchie des sources](hierarchie_sources.md) "
      "(seuil : rang 1 ou 2 ; le rang le plus élevé l'emporte).")
    w("")
    w("**Tout est ouvert à la critique.** Une preuve manque, une preuve est fausse, un site n'est pas officiel, "
      "un rang est contestable : ouvrez une *issue* avec le modèle "
      f"[« Preuve : proposer ou contester »]({DEPOT}/issues/new?template=preuve.yml). "
      "La règle elle-même se discute avec le modèle "
      f"[« Hiérarchie des sources : débat »]({DEPOT}/issues/new?template=hierarchie.yml).")
    w("")
    w(f"Bilan : **{len(preuves)} candidats retenus**, **{len(indices)} écartés malgré une déclaration de rang 3**, "
      f"**{len(attente)} en attente** (rien de rang 1, 2 ou 3 trouvé), **{len(k['conflits'])} en conflit**, "
      f"**{sum('soutien' in f for f in flux)} soutiens de partis**, **{len(flux)} sites collectés**.")
    w("")
    w("## 1. Candidats retenus (preuve de rang 1 ou 2)")
    w("")
    w("La dernière colonne dit si le site qui porte la preuve a lui-même été établi comme officiel (section 5).")
    w("")
    w("| Candidat | Rang | Preuve | Site établi officiel ? |")
    w("|---|---|---|---|")
    sites = {f["media"].removeprefix("www."): f for f in flux}
    for n in sorted(preuves):
        txt = preuves[n]["preuve"]
        dom = next((d for d in sites if d in txt), None)
        etat = "oui" if dom and "officiel" in sites[dom] else ("**à justifier**" if dom else "site non collecté")
        w(f"| {_cell(n)} | {preuves[n]['rang']} | {_cell(txt)} | {etat} |")
    w("")
    w("## 2. Effet de la règle : candidats écartés malgré une déclaration")
    w("")
    w("Ces personnes se sont déclarées candidates **par leur propre parole** (rang 3 : réseau social, vidéo, "
      "télévision) ou selon la presse (hors rang), mais aucune déclaration n'a été trouvée sur le site de leur "
      "parti ou de leur campagne. **La règle les écarte, et c'est un choix discutable** : elle privilégie ce qui "
      "ne peut pas être renié, au prix d'exclure des candidatures sincères. Elles entrent dès qu'une preuve de "
      "rang 1 ou 2 est trouvée (au plus tard avec les parrainages publiés par le Conseil constitutionnel).")
    w("")
    w("| Personne | Ce qui a été vu | Rang |")
    w("|---|---|---|")
    for n in sorted(indices):
        w(f"| {_cell(n)} | {_cell(indices[n])} | 3 |")
    w("")
    w("Sont aussi annoncés candidats par la presse ou des listes de tiers (hors rang), sans déclaration de rang 1, "
      "2 ou 3 trouvée à ce jour : " + ", ".join(sorted(attente)) + ". "
      "Plusieurs annoncent sur X ou Facebook, que nous ne lisons pas encore : une partie d'entre eux a "
      "probablement une déclaration de rang 3 que nous n'avons pas vue.")
    w("")
    w(f"_Note de recherche_ : {_cell(k['en_attente']['_note'])}")
    w("")
    w("## 3. Conflits entre sources")
    w("")
    w("| Personne | Contradiction |")
    w("|---|---|")
    for n, v in k["conflits"].items():
        w(f"| {_cell(n)} | {_cell(v)} |")
    w("")
    w("## 4. Soutiens de partis (preuve sur le site du parti)")
    w("")
    w("| Parti | Site | Candidat soutenu | Rang | Preuve |")
    w("|---|---|---|---|---|")
    for f in flux:
        if "soutien" in f:
            w(f"| {_cell(f['organisation'])} | {f['media']} | {_cell(f['candidat'])} | {f.get('rang_preuve', '?')} | {_cell(f['soutien'])} |")
    w("")
    w(f"Soutiens non retenus : {_cell(sp['_en_attente'])}")
    w("")
    w("## 5. Sites tenus pour officiels")
    w("")
    w("Un site n'est de rang 2 que s'il se présente lui-même comme officiel ou s'il est désigné par le candidat "
      "ou le parti (règle 4 de la hiérarchie). La colonne « Pourquoi officiel » dit ce qui a été vérifié ; "
      "« à justifier » signale un site dont l'officialité reste à établir.")
    w("")
    w("| Site | Candidat | Organisation | Pourquoi officiel |")
    w("|---|---|---|---|")
    for f in flux:
        w(f"| {f['media']} | {_cell(f.get('candidat', ''))} | {_cell(f.get('organisation', ''))} | {_cell(f.get('officiel', '**à justifier**'))} |")
    w("")
    w("## 6. Historique des listes")
    w("")
    w("| Date | Changement |")
    w("|---|---|")
    for h in k["historique"]:
        w(f"| {h['date']} | {_cell(h['changement'])} |")
    w("")
    return "\n".join(o)


def main():
    lex = json.loads((RACINE / "config" / "lexicons.json").read_text(encoding="utf-8"))
    src = json.loads((RACINE / "config" / "sources.json").read_text(encoding="utf-8"))
    SORTIE.write_text(build(lex, src), encoding="utf-8")
    print(f"écrit : {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
