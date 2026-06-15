#!/usr/bin/env python3
"""
Curated, auth'suz + CORS destekli "denenebilir" API'lerin listesi.
Her biri icin canli ornek response cekip data/examples.json'a onbellege alir.
Arayuz once canli 'Dene' dener; CORS/erisim hatasinda bu onbellekteki ornege duser.
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

# category: README kategorisiyle ayni isim (eslestirme icin)
TRYABLE = [
    {"category": "Animals", "name": "Cat Facts", "endpoint": "https://catfact.ninja/fact",
     "description": "Rastgele kedi bilgisi (random cat fact)"},
    {"category": "Animals", "name": "Dog CEO", "endpoint": "https://dog.ceo/api/breeds/image/random",
     "description": "Rastgele kopek fotografi URL'si"},
    {"category": "Games & Comics", "name": "PokeAPI", "endpoint": "https://pokeapi.co/api/v2/pokemon/ditto",
     "description": "Pokemon verileri (ornek: ditto)"},
    {"category": "Games & Comics", "name": "Open Trivia DB", "endpoint": "https://opentdb.com/api.php?amount=1",
     "description": "Rastgele bilgi yarismasi sorusu"},
    {"category": "Geocoding", "name": "REST Countries", "endpoint": "https://restcountries.com/v3.1/name/turkey",
     "description": "Ulke bilgileri (ornek: Turkiye)"},
    {"category": "Weather", "name": "Open-Meteo", "endpoint": "https://api.open-meteo.com/v1/forecast?latitude=41.01&longitude=28.98&current_weather=true",
     "description": "Anlik hava durumu (Istanbul) - anahtarsiz"},
    {"category": "Science & Math", "name": "Sunrise Sunset", "endpoint": "https://api.sunrise-sunset.org/json?lat=41.01&lng=28.98",
     "description": "Gun dogumu/batimi saatleri (Istanbul)"},
    {"category": "Science & Math", "name": "SpaceX", "endpoint": "https://api.spacexdata.com/v4/launches/latest",
     "description": "SpaceX son firlatma bilgisi"},
    {"category": "Cryptocurrency", "name": "CoinGecko", "endpoint": "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd",
     "description": "Bitcoin/Ethereum anlik fiyat (USD)"},
    {"category": "Currency Exchange", "name": "Exchange Rate (open.er-api)", "endpoint": "https://open.er-api.com/v6/latest/USD",
     "description": "USD bazli guncel doviz kurlari - anahtarsiz"},
    {"category": "Personality", "name": "Advice Slip", "endpoint": "https://api.adviceslip.com/advice",
     "description": "Rastgele tavsiye"},
    {"category": "Personality", "name": "Agify", "endpoint": "https://api.agify.io?name=michael",
     "description": "Isimden yas tahmini"},
    {"category": "Personality", "name": "Genderize", "endpoint": "https://api.genderize.io?name=luc",
     "description": "Isimden cinsiyet tahmini"},
    {"category": "Entertainment", "name": "Chuck Norris Jokes", "endpoint": "https://api.chucknorris.io/jokes/random",
     "description": "Rastgele Chuck Norris esprisi"},
    {"category": "Entertainment", "name": "Official Joke API", "endpoint": "https://official-joke-api.appspot.com/random_joke",
     "description": "Rastgele saka (setup/punchline)"},
    {"category": "Entertainment", "name": "Yes/No", "endpoint": "https://yesno.wtf/api",
     "description": "Rastgele evet/hayir + gif"},
    {"category": "Entertainment", "name": "Useless Facts", "endpoint": "https://uselessfacts.jsph.pl/api/v2/facts/random",
     "description": "Rastgele ilginc bilgi"},
    {"category": "Test Data", "name": "JSONPlaceholder", "endpoint": "https://jsonplaceholder.typicode.com/posts/1",
     "description": "Sahte REST verisi (test/prototip)"},
    {"category": "Test Data", "name": "Random User", "endpoint": "https://randomuser.me/api/",
     "description": "Rastgele sahte kullanici verisi"},
    {"category": "Dictionaries", "name": "Free Dictionary", "endpoint": "https://api.dictionaryapi.dev/api/v2/entries/en/hello",
     "description": "Ingilizce kelime tanimi (ornek: hello)"},
    {"category": "Books", "name": "Open Library", "endpoint": "https://openlibrary.org/api/books?bibkeys=ISBN:0451526538&format=json&jscmd=data",
     "description": "ISBN'den kitap bilgisi"},
    {"category": "Calendar", "name": "Nager.Date Holidays", "endpoint": "https://date.nager.at/api/v3/PublicHolidays/2026/TR",
     "description": "Turkiye 2026 resmi tatilleri"},
    {"category": "Development", "name": "IP API (ipify)", "endpoint": "https://api.ipify.org?format=json",
     "description": "Genel IP adresini dondurur"},
    {"category": "Food & Drink", "name": "TheMealDB", "endpoint": "https://www.themealdb.com/api/json/v1/1/random.php",
     "description": "Rastgele yemek tarifi"},
    {"category": "Food & Drink", "name": "TheCocktailDB", "endpoint": "https://www.thecocktaildb.com/api/json/v1/1/random.php",
     "description": "Rastgele kokteyl tarifi"},
    {"category": "Art & Design", "name": "Art Institute of Chicago", "endpoint": "https://api.artic.edu/api/v1/artworks?limit=1",
     "description": "Sanat eseri verisi"},
]

HEADERS = {"User-Agent": "polenist-apis-demo/1.0", "Accept": "application/json"}


def fetch(url: str):
    # macOS Python SSL sorununu atlamak icin curl kullaniyoruz (README ile ayni yol).
    proc = subprocess.run(
        ["curl", "-sSL", "--max-time", "20",
         "-H", f"User-Agent: {HEADERS['User-Agent']}",
         "-H", f"Accept: {HEADERS['Accept']}", url],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"curl exit {proc.returncode}")
    raw = proc.stdout
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"_raw": raw[:2000]}


def main():
    out = []
    for item in TRYABLE:
        rec = dict(item)
        rec["method"] = "GET"
        rec["cors"] = True
        try:
            rec["example"] = fetch(item["endpoint"])
            rec["exampleOk"] = True
            status = "OK"
        except Exception as e:  # noqa
            rec["example"] = {"_error": f"Ornek alinamadi: {e}"}
            rec["exampleOk"] = False
            status = f"FAIL ({e})"
        print(f"  {item['name']:<28} {status}")
        out.append(rec)

    DATA.mkdir(exist_ok=True)
    (DATA / "examples.json").write_text(
        json.dumps({"tryable": out}, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    ok = sum(1 for r in out if r["exampleOk"])
    print(f"\nOK -> {ok}/{len(out)} ornek onbellege alindi")


if __name__ == "__main__":
    main()
