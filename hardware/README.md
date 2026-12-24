# Donanım

KiCad **10.x** projeleri ve ortak kütüphane.

| Yol | İçerik |
|---|---|
| `devboard/` | Protokol geliştirme kartının KiCad projesi |
| `devboard/docs/revb-devboard-listesi.md` | revB'nin kararları, pinleri, parça değerleri ve çalıştırma sırası. Şemada bir pin değişirse önce 3. bölüm düzeltilir. |
| `devboard/docs/revb-devboard-semalar.pdf` | USB köşesinin yerleşimi ve pin pin bağlantıları |
| `<kart>/production/` | Üretime gönderilen her revizyonun çıktıları (`revB/` gibi) |
| `node/` | Saha kartı için ayrıldı, henüz boş |
| `gateway/` | Merkez kart için ayrıldı, henüz boş |
| `lib/rf_symbols.kicad_sym` | Elle çizilen semboller (`rf_symbols`) |
| `lib/rf_footprints.pretty/` | Elle çizilen footprint'ler (`rf_footprints`) |
| `lib/3dmodels/` | Elle eklenen 3D modeller, Git LFS'te |
| `lib/rf_jlc.*` | JLCImport ile indirilen semboller, footprint'ler ve 3D modeller (`rf_jlc`) |
| `lib/*-lib-table.template` | Yeni kart açarken kopyalanan kütüphane tabloları |

## KiCad kütüphanesi

Kartlar ortak kütüphaneyi göreli yolla kullanır. Yeni bir kart açarken `hardware/lib/` içindeki iki şablonu kart klasörüne kopyala:

```
cp hardware/lib/sym-lib-table.template hardware/<kart>/sym-lib-table
cp hardware/lib/fp-lib-table.template  hardware/<kart>/fp-lib-table
```

Şablonlardaki yollar şunlar:

```
${KIPRJMOD}/../lib/rf_symbols.kicad_sym
${KIPRJMOD}/../lib/rf_footprints.pretty
${KIPRJMOD}/../lib/rf_jlc.kicad_sym
${KIPRJMOD}/../lib/rf_jlc.pretty
${KIPRJMOD}/../lib/3dmodels/<model>.step          ← elle eklenen footprint'lerde 3D yolu
${KIPRJMOD}/../lib/rf_jlc.3dshapes/<model>.wrl    ← JLCImport footprint'lerinde 3D yolu
```

`/Users/...` ya da `C:\...` gibi mutlak yollar yazılmaz, yazılırsa proje başka bir bilgisayarda açılmaz. `kicad_check.py` mutlak yol bulursa hata verir.

### JLCImport ayarı (her bilgisayarda bir kez)

JLCImport parçaları doğrudan ortak lib'e, `rf_jlc` adıyla indirecek şekilde ayarlanır:

1. PCB editöründe JLCImport'u aç.
2. Hedef (destination) olarak **Global**'i seç.
3. Klasör olarak repodaki `hardware/lib` klasörünü göster (ör. `~/Desktop/rf/hardware/lib`).
4. Kütüphane adına (Library) **`rf_jlc`** yaz.

Bundan sonra indirilen her parça `rf_jlc.kicad_sym`, `rf_jlc.pretty/` ve `rf_jlc.3dshapes/` içine düşer, ayrıca bir şey yapılmaz.

JLCImport, varsayılan klasör dışına indirdiğinde 3D model yolunu mutlak yazar (`/Users/.../rf_jlc.3dshapes/X.wrl`). Bu yol başka bilgisayarda yoktur. Commit sırasında çalışan hook bu yolları `${KIPRJMOD}/../lib/rf_jlc.3dshapes/X.wrl` hâline getirir. Elle çalıştırmak için: `python3 tools/fix_3d_paths.py`.

### Diğer durumlar

JLCImport yanlışlıkla **Project** modunda kalırsa parçalar kartın klasörüne düşer (`hardware/devboard/JLCImport.*`) ve hook commit'i durdurur. KiCad'i kapatıp şunu çalıştır:

```
python3 tools/lib_import.py
```

Parçalar `rf_jlc`'ye taşınır, şema ve PCB'deki referanslar düzeltilir, kart klasörü temizlenir.

PCM'den kurulan JLCPCB kütüphanesi gibi başka bir kütüphaneden parça kopyalamak için:

```
python3 tools/lib_import.py --from ~/Documents/KiCad/10.0/3rdparty STM32F103C8T6
```

## Üretim ve revizyon

KiCad kaynağı her kart için tek kopyadır. Yeni revizyon için klasör kopyalanmaz.

1. Çizim her zaman `hardware/<kart>/` içinde yapılır.
2. Üretimden önce uyarılar ve istisnalar da denetlenir: `python3 tools/kicad_check.py devboard --production`.
3. Kart üretime gönderilirken çıktılar üretilir: `python3 tools/export_production.py devboard B`. Çıktılar `production/revB/` içine yazılır ve bir daha değiştirilmez.
4. Aynı gün `<kart>-rev<Harf>` tag'i atılır ve push edilir. GitHub Actions kontrolü tekrarlar, temizse çıktıları Release olarak yayınlar.
5. Kart gelince bulunan hatalar aynı klasördeki `errata.md` dosyasına yazılır. Üretim çıktısı değildir, revizyon gönderildikten sonra değişen tek dosya budur.
6. Düzeltmeler yine aynı KiCad dosyalarında yapılır. Başlık bloğu ve silkscreen bir sonraki revizyona çekilir.
7. Errata'daki bütün satırlar kapanmadan sonraki revizyon üretime gitmez.

```
git tag -a devboard-revB -m "devboard revB üretime gönderildi"
git push origin devboard-revB
```

`production/rev<X>/` içeriği:

| Dosya | İçerik |
|---|---|
| `gerber/` | Üreticiye gönderilen gerber ve delik dosyaları |
| `<kart>-rev<X>-gerber.zip` | Aynı dosyaların üreticiye yüklenen paketi |
| `bom.csv` | Engineering BOM: referans, değer, footprint, kart başına adet, MPN, LCSC kodu. MPN'i farklı parçalar ayrı satırdadır. |
| `positions.csv` | Dizgi için parça konumları |
| `schematic.pdf` | O revizyonun şeması |
| `errata.md` | Kart geldikten sonra bulunan hatalar |

MPN sembolün `MPN` alanından okunur. JLCImport'un indirdiği parçalarda bu bilgi `Manufacturer Part` alanındadır, script ikisini de okur. Satıcı, fiyat ve stok bilgisi BOM'a girmez.

Eski bir revizyonun dosyalarını incelemek için tag'i aç, sonra geri dön. `devboard-revA` üretime gönderilmemiş, iptal edilmiş bir tasarımdır.

```
git checkout devboard-revA
git checkout main
```
