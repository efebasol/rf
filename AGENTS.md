# rf

LoRa haberleşmesini tek devboard üzerinde iki Ra-01SH ile doğruluyoruz.
Şu anki kapsam revB tasarımı, tek kart bring-up ve temel P2P.
İkinci kart, saha testleri ve bağımsız node/gateway tasarımları ihtiyaç doğunca ele alınır.

## Nereden başlanır?

| Soru | Kaynak |
|---|---|
| Sistem nereye gidiyor? | [Mimari](docs/architecture.excalidraw) |
| Sırada ne var? | [next](https://github.com/efebasol/rf/issues?q=is%3Aissue+is%3Aopen+label%3Anext) ve issue bağımlılıkları |
| Kartta hangi pin, bağlantı veya kısıt var? | [revB](hardware/devboard/docs/revb-devboard-listesi.md) ve güncel KiCad dosyaları |
| Değişiklik nasıl gönderilir? | [Katkı akışı](CONTRIBUTING.md) |

## Çalışma sınırları

- Efe'nin verdiği yetki kapsamındaki işleri tekrar onay istemeden tamamla. Yalnızca taslak istendiyse yayımlama. Kapsam dışı mimari, donanım veya yayın kararlarını sor.
- KiCad dosyalarını Efe düzenler. Açıkça istenmedikçe yalnızca incele ve bulguları bildir. Sipariş verme.
- Güncel durumu GitHub'da tut. Bir işi yalnızca kabul kriterleri karşılandığında kapat. Yapılmamış testi başarılı gösterme.
- Türkçe yaz, teknik terimleri İngilizce bırak. Önce tablo veya çizim kullan. Gerekçeyi kararın anlaşılması için gerektiği kadar anlat.
- Özel pano bağlantılarını, sohbetleri ve satın alma kayıtlarını public repoya taşıma.

## Teknik kontrol

- Komponent seçimi, KiCad çizimi, firmware geliştirme, fiziksel ölçüm ve satın alma Efe'ye aittir. Açık bir görev verilmedikçe bunları üstlenme. KiCad açıkken dosyaları değiştirme.
- revA tarihsel referanstır. Planı revB listesiyle, uygulamayı KiCad ve datasheet ile doğrula. Hesap, varsayım ve ölçümü ayır.
- Kısa bir branch kullan. PR kontrollerini incele. Tag ve merge işlemlerini yalnızca yetki kapsamında yap. Botun uyguladığı issue dosyalarını geri yükleme.
