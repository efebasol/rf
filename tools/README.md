# Yardımcı scriptler

Python 3.10+ yeterli, ek paket gerekmez. Komutlar reponun kök dizininde çalıştırılır.

| Dosya | Ne işe yarar |
|---|---|
| `kicad_check.py` | ERC, DRC ve mutlak yol kontrolü. GitHub Actions da bunu çalıştırır. |
| `kicad_diff.py` | İki sürüm arasındaki şema ve PCB farkını tarayıcıda açılan bir sayfa olarak gösterir. |
| `export_production.py` | Gerber, delik, BOM, pozisyon ve şema PDF'ini `production/rev<X>/` altına üretir. |
| `fix_3d_paths.py` | JLCImport'un yazdığı mutlak 3D model yollarını göreli yola çevirir. Commit sırasında kendiliğinden çalışır. |
| `lib_import.py` | Kart klasörüne yanlışlıkla inen ya da başka bir kütüphanedeki parçaları `rf_jlc`'ye taşır. Kullanımı [hardware/README.md](../hardware/README.md#diğer-durumlar) dosyasında. |
| `kicad_common.py` | Ortak kod: kicad-cli'yi bulma, kartları listeleme |
| `templates/errata.md` | Errata şablonu. `export_production.py` yeni revizyonun klasörüne kopyalar. |

## Kontrol

```
python3 tools/kicad_check.py                       # bütün kartlar, yalnız hatalar durdurur
python3 tools/kicad_check.py devboard --warnings   # uyarı ve istisnalar da hata sayılır
python3 tools/kicad_check.py devboard --production # üretim öncesi: uyarılar hata sayılır, istisnalar listelenir
```

Raporlar `build/check/<kart>/` altına yazılır.

## Fark

```
python3 tools/kicad_diff.py --open                 # son commit ile kaydedilmemiş değişiklikler
python3 tools/kicad_diff.py devboard-revA main --open
```

Her şema sayfası ve PCB katmanı için eski, yeni ve fark görünümü üretir. Farkta kırmızı silineni, yeşil ekleneni gösterir. Değişmeyen sayfalar listede gri kalır.

## Üretim çıktıları

```
python3 tools/export_production.py devboard B
```

Dolu bir revizyon klasörünün üzerine yazmaz. MPN'i boş kalan parçaları sonda listeler. Çıktıların anlamı ve revizyon adımları [hardware/README.md](../hardware/README.md#üretim-ve-revizyon) dosyasında.

## kicad-cli

Scriptler kicad-cli'yi kendisi bulur (Mac'te `/Applications/KiCad`, Windows'ta `Program Files/KiCad`). Başka bir yerdeyse `KICAD_CLI` ortam değişkeniyle yolu verilir.
