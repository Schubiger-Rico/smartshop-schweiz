#!/usr/bin/env bash
# Alle sEBU-Tests auf einmal: parallel, zeigt nur Fehler, lässt die Bildschirmfotos im Repo unverändert.
# Aufruf: bash tests/alle.sh   |  nur einzelne: bash tests/alle.sh t4 t5   |  Anzahl parallel: P=4 bash tests/alle.sh
cd "$(dirname "$0")/.." || exit 1
P=${P:-6}
shopt -s nullglob

# Bildschirmfotos merken: unveränderte, die Git kennt, und solche, die Git nicht kennt
keep=(); new0=()
for f in s[0-9]*.png; do
  if git ls-files --error-unmatch "$f" >/dev/null 2>&1; then
    git diff --quiet -- "$f" && keep+=("$f")
  else
    new0+=("$f")
  fi
done

# Welche Tests: alle oder die angegebenen (t4 oder tests/t4.py)
if [ $# -gt 0 ]; then T=(); for a in "$@"; do a=$(basename "$a" .py); T+=("tests/$a.py"); done
else T=(tests/t*.py); fi

out=$(mktemp -d)
printf '%s\n' "${T[@]}" | xargs -P "$P" -I{} sh -c '
  n=$(basename {} .py)
  timeout 300 python3 {} >"'"$out"'/$n.log" 2>&1
  if tail -1 "'"$out"'/$n.log" | grep -q "\[\]"; then echo ok >"'"$out"'/$n.res"; fi'

ok=0; bad=0
for f in "${T[@]}"; do
  n=$(basename "$f" .py)
  if [ -f "$out/$n.res" ]; then ok=$((ok+1)); else
    bad=$((bad+1)); echo "❌ $n:"; tail -4 "$out/$n.log" | sed 's/^/   /'
  fi
done

# Bildschirmfotos zurücksetzen bzw. neu entstandene wegräumen
[ ${#keep[@]} -gt 0 ] && git checkout -q -- "${keep[@]}"
for f in s[0-9]*.png; do
  git ls-files --error-unmatch "$f" >/dev/null 2>&1 && continue
  printf '%s\n' "${new0[@]}" | grep -qxF "$f" || rm -f "$f"
done
rm -rf "$out"

echo "Tests: $ok ok, $bad Fehler"
[ "$bad" -eq 0 ]
