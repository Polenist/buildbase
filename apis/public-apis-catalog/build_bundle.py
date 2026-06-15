#!/usr/bin/env python3
"""
data/apis.json + data/examples.json -> data/bundle.js
bundle.js, veriyi window global'lerine yazar; boylece arayuz hem yerel sunucuda
hem de dosyaya cift tiklayarak (file://) calisir, fetch/CORS gerektirmez.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

apis = json.loads((DATA / "apis.json").read_text(encoding="utf-8"))
examples = json.loads((DATA / "examples.json").read_text(encoding="utf-8"))

bundle = (
    "// Otomatik uretildi: build_bundle.py — elle duzenlemeyin.\n"
    "window.__APIS__ = " + json.dumps(apis, ensure_ascii=False) + ";\n"
    "window.__EXAMPLES__ = " + json.dumps(examples, ensure_ascii=False) + ";\n"
)
(DATA / "bundle.js").write_text(bundle, encoding="utf-8")
print(f"OK -> data/bundle.js ({len(bundle)//1024} KB)")
