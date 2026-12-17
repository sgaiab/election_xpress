#!/bin/sh
# Règle de sécurité d'election_xpress : rien ne part dans le dépôt public sans passer ce contrôle.
#
#   1. Liste blanche : seuls les fichiers aux emplacements prévus sont acceptés.
#   2. Taille : aucun fichier de plus de 1 Mo (une base ou un export de données serait plus gros).
#   3. Contenu : aucune adresse e-mail (sauf l'adresse masquée GitHub), aucune adresse IP,
#      aucun jeton ni clé secrète.
#   4. Auteur : chaque commit doit être signé avec l'adresse masquée GitHub.
#
# Usage : verifier.sh index        fichiers prêts à être enregistrés (crochet pre-commit)
#         verifier.sh commit <sha> un commit sur le point d'être envoyé (crochet pre-push)
#         verifier.sh tout         tous les fichiers suivis (vérification sur GitHub)
#
# En cas de refus, le message donne le fichier et le numéro de ligne, jamais la valeur trouvée.

set -u

AUTORISES='^(README\.md|LICENSE|LICENSE-docs|CITATION\.cff|CONTRIBUTING\.md|\.gitignore|\.gitattributes|\.githooks/[A-Za-z0-9_.-]+|\.github/workflows/[A-Za-z0-9_.-]+\.yml|\.github/ISSUE_TEMPLATE/[A-Za-z0-9_.-]+\.yml|docs/[A-Za-z0-9_.-]+\.md|audit/[A-Za-z0-9_.-]+\.md|articles/[A-Za-z0-9_.-]+\.md|articles/images/[A-Za-z0-9_.-]+\.(png|jpg|jpeg|svg)|config/[A-Za-z0-9_.-]+\.json|config/frozen/[A-Za-z0-9_./-]+|electionxpress/[A-Za-z0-9_/.-]+\.py|tests/[A-Za-z0-9_/.-]+\.py|tests/fixtures/[A-Za-z0-9_.-]+)$'

EMAIL='[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
IP='(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}($|[^0-9.])'
SECRET='github_pat_|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|xox[abp]-[A-Za-z0-9-]+'
EMAIL_AUTORISEE='users\.noreply\.github\.com'
TAILLE_MAX=1000000

ERREURS=0
LISTE=$(mktemp)
trap 'rm -f "$LISTE"' EXIT

refuser() {
    echo "  REFUSÉ  $1"
    ERREURS=$((ERREURS + 1))
}

lignes() { # numéros de ligne (jamais la valeur) où un motif apparaît
    grep -I -n -E -- "$1" | cut -d: -f1 | sort -un | head -5 | tr '\n' ' '
}

verifier_fichier() { # $1 = chemin, $2 = préfixe Git (":" pour l'index, "<sha>:" pour un commit)
    f="$1"; ref="$2"
    if ! printf '%s\n' "$f" | grep -Eq "$AUTORISES"; then
        refuser "$f : emplacement non prévu par la liste blanche"
        return
    fi
    taille=$(git cat-file -s "$ref$f" 2>/dev/null || echo 0)
    if [ "$taille" -gt "$TAILLE_MAX" ]; then
        refuser "$f : fichier trop gros ($taille octets, maximum $TAILLE_MAX)"
    fi
    case "$f" in .githooks/*) return ;; esac   # ce script contient les motifs eux-mêmes
    l=$(git show "$ref$f" | grep -v -E "$EMAIL_AUTORISEE" | lignes "$EMAIL")
    [ -n "$l" ] && refuser "$f : adresse e-mail, ligne(s) $l"
    l=$(git show "$ref$f" | lignes "$IP")
    [ -n "$l" ] && refuser "$f : adresse IP, ligne(s) $l"
    l=$(git show "$ref$f" | lignes "$SECRET")
    [ -n "$l" ] && refuser "$f : jeton ou clé secrète, ligne(s) $l"
}

verifier_auteur() { # $1 = sha
    for e in $(git log -1 --format='%ae %ce' "$1"); do
        if ! printf '%s\n' "$e" | grep -Eq "$EMAIL_AUTORISEE\$"; then
            refuser "commit $(git rev-parse --short "$1") : signé avec une adresse non masquée (attendu : ...@users.noreply.github.com)"
            return
        fi
    done
}

case "${1:-}" in
    index)
        git diff --cached --name-only --diff-filter=ACMR > "$LISTE"
        while IFS= read -r f; do verifier_fichier "$f" ":"; done < "$LISTE"
        email=$(git config user.email)
        printf '%s\n' "$email" | grep -Eq "$EMAIL_AUTORISEE\$" || refuser "configuration Git : user.email n'est pas l'adresse masquée GitHub"
        ;;
    commit)
        sha="$2"
        git diff-tree --no-commit-id --root --name-only -r --diff-filter=ACMR "$sha" > "$LISTE"
        while IFS= read -r f; do verifier_fichier "$f" "$sha:"; done < "$LISTE"
        verifier_auteur "$sha"
        ;;
    tout)
        git ls-files > "$LISTE"
        while IFS= read -r f; do verifier_fichier "$f" "HEAD:"; done < "$LISTE"
        for c in $(git rev-list HEAD); do verifier_auteur "$c"; done
        ;;
    *)
        echo "usage : verifier.sh index | commit <sha> | tout" >&2
        exit 2
        ;;
esac

if [ "$ERREURS" -gt 0 ]; then
    echo ""
    echo "Contrôle de sécurité : $ERREURS problème(s). Rien n'a été enregistré ni envoyé."
    echo "Corrigez, ou retirez le fichier avec : git restore --staged <fichier>"
    exit 1
fi
echo "Contrôle de sécurité : OK."
exit 0
