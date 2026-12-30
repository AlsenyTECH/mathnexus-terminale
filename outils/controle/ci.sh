# Attend les contrôles GitHub du commit courant et affiche les nouvelles versions en brouillon
S=$(git rev-parse HEAD); for i in $(seq 1 25); do sleep 12; R=$(gh api repos/AlsenyTECH/mathnexus-terminale/commits/$S/check-runs --jq '.check_runs[]|[.id,.name,.status,.conclusion]|@tsv'); [ -n "$R" ] && ! echo "$R" | grep -qv completed && break; done; echo "$R"
gh api repos/AlsenyTECH/mathnexus-terminale/actions/jobs/$(echo "$R"|head -1|cut -f1)/logs 2>&1 | grep -iE "Rien de nouveau|Nouvelle version|erreur|refus" | cut -c30-220
