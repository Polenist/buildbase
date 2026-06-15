#!/usr/bin/env bash
# public-apis verisini yeniden cek + ornekleri tazele + bundle uret.
# Kullanim: ./refresh.sh
set -e
cd "$(dirname "$0")"

echo "1/4 · README indiriliyor…"
curl -sL https://raw.githubusercontent.com/public-apis/public-apis/master/README.md -o /tmp/public-apis-readme.md

echo "2/4 · katalog ayristiriliyor (data/apis.json)…"
python3 parse.py

echo "3/4 · canli ornekler tazeleniyor (data/examples.json)…"
python3 gen_examples.py

echo "4/4 · bundle uretiliyor (data/bundle.js)…"
python3 build_bundle.py

echo "Bitti. Yerelde acmak icin:  python3 -m http.server 8731  ->  http://localhost:8731"
