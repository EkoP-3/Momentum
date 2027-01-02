#!/bin/bash
# Kapak katmanlarını çizer ve birleştirir: T3=<web3d kopyası, ex/t_k ve ex/c_card aktarılmış> bash thumbnail.sh <katman klasörü> <çıktı.jpg> ["YAZI"]
HERE="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; L="$(cd "$1" && pwd)"; O="$(realpath "$2")"; T="${3:-LAST \$5,000}"; cd "${T3:?}" || exit 1
Q="w=1920&h=1080&s=8&bl=.12&ak=.95&mb=0"; MK="ao=0&bl=0&mask=1"; J='^(body|tail|pl|eng|eni|gr.001|wh)'; M='^cs(\.|%24)'; C1="0,6.1,3.75,-.15,-.3,4.55,37"; C2="-2.2,6.0,3.3,.75,1.9,3.1,19"; C3="-1.2,6.4,4.3,-.25,2.0,2.75,15"
one(){ node cap.cjs "$L/$1" "$2" "$3" > /dev/null && mv "$L/$1/"*.png "$L/$1.png" && rmdir "$L/$1"; }
if [ -z "$NODRAW" ]; then
  one kubo "t_k:30" "$Q&cam=$C1" & one kubo_m "t_k:30" "$Q&cam=$C1&$MK&only=^(k_|chip|che)" & one jet "c_card:4" "$Q&ex=.82&bl=.02&cam=$C2&only=$J" & wait
  one jet_m "c_card:4" "$Q&cam=$C2&$MK&only=$J" & one cash "c_card:4" "$Q&ex=.82&bl=.02&cam=$C3&only=$M" & one cash_m "c_card:4" "$Q&cam=$C3&$MK&only=$M" & wait
fi
"$HOME/kubo-venv/bin/python" "$HERE/thumbnail.py" "$L" "$O" "$T"
