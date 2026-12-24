| Yol | İçerik |
|---|---|
| `devboard/` | Protokol geliştirme kartının KiCad projesi |
| [Pinler](devboard/docs/pinmap.md) | Şemada pin değişirse aynı PR'da güncelle. |
| [revB rehberi](devboard/docs/revb-devboard-listesi.md) | Teknik değerler ve kaynaklar |
| [Şema PDF](devboard/docs/revb-devboard-semalar.pdf) | USB köşesinin yerleşimi ve pin pin bağlantıları |
| `<kart>/production/` | Üretime gönderilen her revizyonun çıktıları (`revB/` gibi) |
| `node/` | Saha kartı için ayrıldı, henüz boş |
| `gateway/` | Merkez kart için ayrıldı, henüz boş |
| `lib/rf_symbols.kicad_sym` | Elle çizilen semboller (`rf_symbols`) |
| `lib/rf_footprints.pretty/` | Elle çizilen footprint'ler (`rf_footprints`) |
| `lib/3dmodels/` | Elle eklenen 3D modeller, Git LFS'te |
| `lib/rf_jlc.*` | JLCImport ile indirilen semboller, footprint'ler ve 3D modeller (`rf_jlc`) |
| `lib/*-lib-table.template` | Yeni kart açarken kopyalanan kütüphane tabloları |

| KiCad 10 · JLCImport | Ayar |
|---|---|
| Destination | Global |
| Klasör | `hardware/lib` |
| Library | `rf_jlc` |
| 3D yolları | `${KIPRJMOD}/../lib/` · [Düzeltme komutları](../tools/README.md) |
| Yeni kart | `hardware/lib/*-lib-table.template` → kart klasörüne `sym-lib-table` ve `fp-lib-table` |

| Revizyon | Kayıt |
|---|---|
| revA | İptal · `devboard-revA` etiketi |
| KiCad | Tek kaynak `hardware/<kart>/` · yeni revizyonda başlık ve serigrafi güncel |
| Üretim | [Kontrol ve dışa aktarma](../tools/README.md) · `production/revB/` sabit · yalnız `errata.md` güncellenir |
| Gerber gönderim günü | `git tag -a devboard-revB -m "devboard revB üretime gönderildi"` → `git push origin devboard-revB` |
| MPN | `MPN` veya `Manufacturer Part` · farklı MPN ayrı satır · satıcı, fiyat ve stok özel kayıtta |

| Dosya | İçerik |
|---|---|
| `gerber/` | Üreticiye gönderilen gerber ve delik dosyaları |
| `<kart>-rev<X>-gerber.zip` | Aynı dosyaların üreticiye yüklenen paketi |
| `bom.csv` | Engineering BOM: referans, değer, footprint, kart başına adet, MPN, LCSC kodu. MPN'i farklı parçalar ayrı satırdadır. |
| `positions.csv` | Dizgi için parça konumları |
| `schematic.pdf` | O revizyonun şeması |
| `errata.md` | Kart geldikten sonra bulunan hatalar |
