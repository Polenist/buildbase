---
blok: public-apis-catalog
yetenek: apis
tek_cumle: public-apis listesindeki 1563 ücretsiz açık API'yi kategorize eden, 26'sı canlı denenebilir, bağımlılıksız statik web kataloğu
olgunluk: prod
canli: true
etiketler: [api, katalog, static, public-apis, auth'suz, light-mode]
kaynak_repo: TODO
guncelleme: 2026-06-15
---

# Polenist · Açık API Kataloğu

> **1563 API · 51 kategori · 26 canlı-denenebilir.** Saf HTML/CSS/JS — bağımlılık yok, derleme adımı yok.

## Ne işe yarar

Yeni bir SaaS/ürün planlarken **hangi hazır ve ücretsiz API'lerin** var olduğunu kategorilere göre hızlıca taramak için. Auth gerektirmeyen + CORS destekli seçili API'lerde, arayüzden **tek tıkla gerçek istek** atılıp canlı yanıt görülebiliyor; engellenirse önbellekteki örnek gösteriliyor.

- Arama (isim/açıklama/kategori) + filtreler: Denenebilir · Auth gerektirmez · HTTPS · CORS
- Light mode, Polenist paleti (solid renkler, gradient yok)

## Ne zaman kullan / kullanma

- **Kullan:** "Şu özellik için hazır bir veri/servis API'si var mı?" sorusuna hızlı cevap ararken; auth'suz bir endpoint'i hemen denemek isterken.
- **Kullanma:** Ücretli/kurumsal SLA'lı API seçimi yaparken (liste topluluk derlemesi, garanti vermez).

## Sana ne verir (somut çıktılar)

- `data/apis.json` — 1563 API'nin yapılandırılmış listesi (isim, açıklama, kategori, auth, https, cors)
- `data/examples.json` — 26 canlı-denenebilir API için örnek yanıtlar
- `data/bundle.js` — arayüze gömülü birleşik veri (arayüzün okuduğu tek dosya)
- Çalışan light-mode arayüz: `index.html` + `app.js` + `styles.css`

## Nasıl entegre edersin / çalıştırırsın

Veri `data/bundle.js`'e gömülü olduğundan `index.html`'i çift tıklayıp açabilirsin. `file://` kısıtlarsa yerel sunucu:

```bash
python3 -m http.server 8731   # -> http://localhost:8731
```

**Veriyi tazeleme** (public-apis güncellenince): `./refresh.sh` sırasıyla `parse.py` (README → apis.json) → `gen_examples.py` (örnekler) → `build_bundle.py` (bundle.js) çalıştırır.

## Bağımlılıklar & lisans

- Çalışma için **bağımlılık yok**. Python 3 yalnızca veri tazeleme araçları için gerekir (`curl` ile çeker).
- Veri kaynağı: [public-apis/public-apis](https://github.com/public-apis/public-apis) (topluluk derlemesi). Listelenen API'ler ilgili üçüncü taraflara aittir.
