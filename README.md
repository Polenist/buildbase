# buildbase

> Polenist'in açık **yapı taşı kütüphanesi** — SaaS kurarken ihtiyacın olan hazır parçalar tek yerde.

Yeni bir ürün planlarken buradan parça seçilir: birinden hazır **API kataloğu**, birinden **UI kiti**, birinden **auth** akışı, birinden **ödeme** bloğu. Her blok hem çalışan/incelenebilir bir proje, hem de planlama yaparken doğrudan kullanılabilen bir referans.

**Canlı site:** https://polenist.github.io/buildbase/ · (GitHub Pages)

## Nasıl kullanılır

1. [`INDEX.md`](INDEX.md)'den ya da canlı siteden ihtiyacın olan **yeteneğe** göre blok seç.
2. Bloğun klasörüne gir, baştaki **kartı** (`README.md`) oku — ne işe yaradığı, ne zaman kullanılacağı, ne verdiği orada.
3. Tam kod blokta: kopyala/uyarla. Ya da kartı doğrudan Claude'a yapıştırıp planlamada kullan.

## Yapı

Bloklar **yeteneğe göre** klasörlenir:

| Klasör | Yetenek |
|---|---|
| `apis/` | Açık/ücretsiz API katalogları ve entegrasyon notları |
| `ui/` | UI bileşenleri, tasarım sistemi MD'leri |
| `auth/` | Kimlik doğrulama akışları |
| `payments/` | Pricing & faturalandırma blokları |
| `infra/` | Deploy & hosting kalıpları |

Her blok = bir klasör + tepesinde standart **kart** (`README.md`, YAML frontmatter'lı).

## Yeni blok ekleme

1. İlgili yetenek klasörü altında `<blok-adi>/` aç, projeyi içine koy.
2. [`_TEMPLATE.md`](_TEMPLATE.md)'yi kopyalayıp bloğun `README.md`'si yap; frontmatter'ı doldur.
3. [`INDEX.md`](INDEX.md)'ye bir satır ekle.
4. Canlı bloksa ana `index.html`'deki karta gerçek bağlantısını ver.

---

Polenist tarafından derlenir. Listelenen kaynaklar ilgili üçüncü taraflara aittir.
