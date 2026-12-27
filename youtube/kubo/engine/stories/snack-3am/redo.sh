#!/bin/bash
# Düzeltilen planların yalnız gereken karelerini yeniden çizer: redo.sh "<eski commit>" "<plan:ilk-son> ..."   (Momentum kökünden)
# Eski commit: motorda şu an uygulı yamanın commit'i. Eski kareler silinmez, ~/snack_old altına taşınır.
set -e
E=youtube/kubo/engine; R="$HOME/town-story-engine"; O="$HOME/snack_old/$(date +%s)"; mkdir -p "$O"
git show "$1:$E/town-story-engine.patch" > "$O/old.patch"; N="$PWD/$E/town-story-engine.patch"
if ! (cd "$R" && git apply --check -R "$N" 2>/dev/null); then (cd "$R" && git apply -R "$O/old.patch" && git apply "$N"); fi
(cd "$R" && PATH="$HOME/blender_shim:$PATH" "$HOME/kubo-venv/bin/python" "$OLDPWD/$E/make_kubo_looks.py")
names=""
for q in $2; do
  n=${q%%:*}; r=${q##*:}; F="$R/bounce/clips/snack_3am/out/$n/frames"; mkdir -p "$O/$n"; names="$names $n"
  for i in $(seq -f %04g "${r%-*}" "${r#*-}"); do [ ! -f "$F/$i.png" ] || mv "$F/$i.png" "$O/$n/"; done
  [ ! -f "youtube/kubo/stories/snack-3am/parts/$n.mp4" ] || mv "youtube/kubo/stories/snack-3am/parts/$n.mp4" "$O/"
done
bash $E/stories/snack-3am/render_shots.sh "${names# }"
