#!/usr/bin/env python3
"""
public-apis README.md -> data/apis.json
Kaynak: https://github.com/public-apis/public-apis  (README.md)

Her kategori '### Kategori' basligi altinda 5 sutunlu bir markdown tablosu
icerir: API | Description | Auth | HTTPS | CORS
Bu script o tabloyu yapilandirilmis JSON'a cevirir.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

RAW_URL = "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

# Index bolumunden sonra gelen gercek kategoriler. APILayer reklam tablosu ve
# "Learn more" gibi bolumleri atlamak icin index'teki kategori adlarini kullaniriz.
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
ROW_RE = re.compile(r"^\|\s*\[")


def fetch_readme() -> str:
    local = Path("/tmp/public-apis-readme.md")
    if local.exists():
        return local.read_text(encoding="utf-8")
    with urllib.request.urlopen(RAW_URL) as r:
        return r.read().decode("utf-8")


def clean(cell: str) -> str:
    return cell.strip().strip("`").strip()


def parse(md: str):
    lines = md.splitlines()

    # 1) Index'teki kategori adlarini topla (gercek kategori whitelist'i)
    index_categories = []
    in_index = False
    for line in lines:
        if line.strip() == "## Index":
            in_index = True
            continue
        if in_index:
            if line.startswith("## ") and line.strip() != "## Index":
                break
            m = re.match(r"\* \[([^\]]+)\]\(#", line)
            if m:
                index_categories.append(m.group(1).strip())
    valid = set(index_categories)

    # 2) Kategori bolumlerini gez
    categories = {}
    current = None
    for line in lines:
        h = re.match(r"^###\s+(.+?)\s*$", line)
        if h:
            name = h.group(1).strip()
            current = name if name in valid else None
            if current and current not in categories:
                categories[current] = []
            continue
        if current and ROW_RE.match(line):
            # | [Name](url) | Description | Auth | HTTPS | CORS |
            parts = [p for p in line.split("|")]
            # split sonrasi bas/son bos elemanlari at
            parts = parts[1:-1] if parts and parts[0].strip() == "" else parts
            if len(parts) < 5:
                continue
            name_cell, desc_cell, auth_cell, https_cell, cors_cell = parts[:5]
            lm = LINK_RE.search(name_cell)
            if not lm:
                continue
            name = lm.group(1).strip()
            url = lm.group(2).strip()
            auth_raw = clean(auth_cell)
            auth_none = auth_raw.lower() in ("no", "", "none")
            categories[current].append({
                "name": name,
                "url": url,
                "description": clean(desc_cell),
                "auth": "Yok" if auth_none else auth_raw,
                "authRequired": not auth_none,
                "https": clean(https_cell).lower().startswith("yes"),
                "cors": clean(cors_cell).strip().lower(),  # yes / no / unknown
            })
    return index_categories, categories


def main():
    md = fetch_readme()
    order, categories = parse(md)

    out_categories = []
    total = 0
    for name in order:
        entries = categories.get(name, [])
        if not entries:
            continue
        total += len(entries)
        out_categories.append({
            "name": name,
            "slug": re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"),
            "count": len(entries),
            "noAuthCount": sum(1 for e in entries if not e["authRequired"]),
            "apis": entries,
        })

    payload = {
        "source": "https://github.com/public-apis/public-apis",
        "categoryCount": len(out_categories),
        "apiCount": total,
        "categories": out_categories,
    }
    DATA.mkdir(exist_ok=True)
    (DATA / "apis.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"OK -> {len(out_categories)} kategori, {total} API")
    # Ozet
    for c in out_categories[:5]:
        print(f"  {c['name']}: {c['count']} ({c['noAuthCount']} auth'suz)")


if __name__ == "__main__":
    sys.exit(main())
