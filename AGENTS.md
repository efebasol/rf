| Konu | Kural |
|---|---|
| rf | LoRa haberleşmesini tek devboard üzerinde iki Ra-01SH ile doğruluyoruz. |
| rf | Şu anki kapsam revB tasarımı, tek kart bring-up ve temel P2P. |
| rf | İkinci kart, saha testleri ve bağımsız node/gateway tasarımları ihtiyaç doğunca ele alınır. |
| Çalışma sınırları | Efe'nin verdiği yetki kapsamındaki işleri tekrar onay istemeden tamamla. Yalnızca taslak istendiyse yayımlama. Kapsam dışı mimari, donanım veya yayın kararlarını sor. |
| Çalışma sınırları | KiCad dosyalarını Efe düzenler. Açıkça istenmedikçe yalnızca incele ve bulguları bildir. Sipariş verme. |
| Çalışma sınırları | Güncel durumu GitHub'da tut. Bir işi yalnızca kabul kriterleri karşılandığında kapat. Yapılmamış testi başarılı gösterme. |
| Çalışma sınırları | Türkçe yaz, teknik terimleri İngilizce bırak. Önce tablo veya çizim kullan. Gerekçeyi kararın anlaşılması için gerektiği kadar anlat. |
| Çalışma sınırları | Özel pano bağlantılarını, sohbetleri ve satın alma kayıtlarını public repoya taşıma. |
| Çalışma sınırları | Kök `README.md` proje tanıtımını, mimari diyagramları ve kurulum adımlarını içerir. Diğer Markdown belgeleri tablo biçimindedir. Anlatımlar Excalidraw’da, görevler Issues’ta kalır. B4/B5 güncellendiğinde `python3 tools/pinmap.py` çalıştır. |
| Teknik kontrol | Komponent seçimi, KiCad çizimi, firmware geliştirme, fiziksel ölçüm ve satın alma Efe'ye aittir. Açık bir görev verilmedikçe bunları üstlenme. KiCad açıkken dosyaları değiştirme. |
| Teknik kontrol | revA tarihsel referanstır. Tasarımı Excalidraw, uygulamayı KiCad ve datasheet ile doğrula. Hesap, varsayım ve ölçümü ayır. |
| Teknik kontrol | Kısa bir branch kullan. PR kontrollerini incele. Tag ve merge işlemlerini yalnızca yetki kapsamında yap. Botun uyguladığı issue dosyalarını geri yükleme. |

| Soru | Kaynak |
|---|---|
| Sistem nereye gidiyor? | [Mimari](docs/architecture.excalidraw) |
| Sırada ne var? | [next](https://github.com/efebasol/rf/issues?q=is%3Aissue+is%3Aopen+label%3Anext) ve issue bağımlılıkları |
| Hangi pin? | [Pin haritası](hardware/devboard/docs/pinmap.md) |
| Bağlantılar ve kısıtlar? | [revB](hardware/devboard/docs/devboard.excalidraw) ve güncel KiCad dosyaları |
| Değişiklik nasıl gönderilir? | [Katkı akışı](CONTRIBUTING.md) |
