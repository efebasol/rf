| Konu | Kural |
|---|---|
| Dal, commit ve PR | Belge, issue dosyası, KiCad, firmware ve workflow değişiklikleri kısa bir dalda yapılır ve PR ile girer. Kontroller kırmızıysa birleştirilmez, tag atılmaz. PR'ı Efe veya açıkça yetkilendirdiği kişi ya da araç birleştirir. |
| Dal, commit ve PR | Commit mesajı Türkçe yazılır, ilgili issue numarası sonda durur: `CH340G bloğu eklendi (#13)`. Bot bir issue'yu kapatırken bu numaraya bakıp ilgili commit'leri gövdeye ekler. |
| Dal, commit ve PR | Çizimi ya da kodu, onu yapandan başkası da kontrol eder. |
| Dal, commit ve PR | Repoyu klonladıktan sonra hook'lar bir kez açılır: `git config core.hooksPath .githooks`. Commit'ten önce 3D model yolları düzeltilir, kart klasöründe kütüphane kalmışsa commit durur. |
| Issue'lar | Güncel görev kaydı GitHub Issues'tur. Boş issue açılamaz, altı formdan biri seçilir: donanım hatası, firmware hatası, özellik, görev, tasarım kararı, soru. |
| Issue'lar | Görev başlığı aşama koduyla başlar: `[M1-04] USB-C ve besleme`. Kod önerilen sırayı gösterir. Teknik engeli olmayan iş öne alınabilir. |
| Issue'lar | Görev altı bölümden oluşur: Amaç, Yapılacaklar, Kritik noktalar, Referanslar, Kabul kriterleri, Sonuçlar. Sonuçlar bölümünde yalnızca o işin gerektirdiği ölçüm ya da çıktı istenir. |
| Issue'lar | Kök `README.md` proje tanıtımını, mimari diyagramları ve kurulum adımlarını içerir. Diğer Markdown belgeleri tablo biçimindedir. Görsel anlatım Excalidraw’da, takip GitHub Issues’ta kalır. Issue teknik tabloya bağlantı verir. |
| Issue'lar | Pano sırası Blocked → Ready → In Progress → Review → Done. Aynı anda en çok bir iş In Progress olur, sıradaki tek iş `next` etiketini alır. |
| Issue'lar | Gerçek ön koşulları GitHub **Blocked by** ile bağla. İlgili issue bağlantısı tek başına engel oluşturmaz. `next` açık ön koşulu olmayan tek işe verilir. Öncelik etkiyi, `next` çalışma sırasını gösterir. |
| Issue'lar | Engineering BOM kart başına adet içerir. PCB sayısı ve montaj planı issue'da yer alabilir. Satın alınacak komponent adedi, satıcı, fiyat ve stok özel Purchasing BOM'da kalır. |
| Etiketler | Gruplar: `tür:`, `alan:`, `kart:`, `rev:`, `öncelik:`, `durum:`. Tam liste [.github/labels.yml](.github/labels.yml) dosyasında. Etiket eklemek ya da değiştirmek için bu dosya düzenlenir. GitHub'daki etiketler dosyaya göre güncellenir, dosyada olmayanlar silinir. |
| Etiketler | Formda seçilen kart, revizyon, alan ve öncelik kendiliğinden etikete dönüşür. Üretilmiş kartta bulunan hata `tür: errata` alır. Sonraki revizyonda düzeltilecekse `durum: sonraki rev` eklenir, revizyon çıkmadan bu etiketli açık issue kalmamalıdır. |
| Issue botu | Issue'ları efebasol-ai[bot] açar ve günceller. Yeni issue için `.github/issues/NNN-kisa-ad.md`, var olanı değiştirmek için `.github/issue-updates/NNN-SS-kisa-ad.md` yazılır. Biçimleri [create_issues.py](.github/scripts/create_issues.py) ve [update_issues.py](.github/scripts/update_issues.py) dosyalarının başında anlatılıyor. |
| Issue botu | Dosyalar `main`'e girince uygulanır. Uygulandığı doğrulanan dosyayı bot siler, geçmişi Git'te kalır. Başarısız ya da belirsiz olan durur ve çalışma kırmızı ya da uyarılı biter. Düzeltip yeniden push etmek ya da Actions → Issue'ları yönet → Run workflow yeterli, tamamlanmış adımlar tekrarlanmaz. Bot olmayan bir milestone ya da etiketi kendiliğinden açmaz. |
| GitHub Actions | KiCad workflow'ları `kicad/kicad:10.0` Docker imajını kullanır. Başka bir sürüm gerekirse Settings → Secrets and variables → Actions → Variables altında `KICAD_IMAGE` tanımlanır. |
| Tag'ler | **Donanım harfi:** Bakırda değişiklik varsa yeni harf açılır. Yalnız BOM'daki bir değer değiştiyse açılmaz, errata'ya not düşülür. |
| Tag'ler | **Firmware sürümü:** Yama hata düzeltmesidir, küçük sayı yeni özellik demektir. Büyük sayı, eski cihazlarla haberleşmeyi bozan bir protokol değişikliğinde artar. |
| Tag'ler | Atılan tag taşınmaz ve silinmez. |
| Tag'ler | Firmware açılışta kartı ve sürümünü seri porta yazar (ör. `node rev B, fw 0.3.0`). |
| Firmware kuralları | Firmware dizini ilk gerçek kodla açılır. O zaman geçerli olacak kurallar: |
| Firmware kuralları | Radyo sürücüsü ve protokol hiçbir pin bilmez, pin bilgisi yalnız kart tanımlarında durur. |
| Firmware kuralları | Protokol taşınabilir C ile yazılır, STM32 HAL'e bağlanmaz. Paket işlemleri bilgisayarda unit testlerle sınanır. |
| Firmware kuralları | Yeni revizyonda pin değişirse eski kartın tanımı kopyalanır, yalnız değişen pinler düzeltilir. |
| Firmware kuralları | CubeMX projeleri CMake olarak üretilir, böylece Mac ve Windows'ta aynı şekilde derlenir. |
| Git LFS | 3D modeller (`.step`, `.stp`, `.wrl`) her değişiklikte repoyu büyüttüğü için Git LFS'te tutulur. Kural `.gitattributes` dosyasında. LFS kurulmadan commit'lenen model normal git'e girer, emin olmak için `git lfs ls-files` çalıştır. GitHub'ın ücretsiz LFS indirme kotası dolmasın diye workflow'lar LFS dosyalarını indirmez. |

| Öncelik | Anlamı |
|---|---|
| kritik | İlerlemeyi engelliyor |
| yüksek | Aşamanın temel işi |
| orta | Normal öncelikli iş |
| düşük | İsteğe bağlı iyileştirme |

| Workflow | Ne zaman çalışır | Ne yapar |
|---|---|---|
| `kicad-check.yml` | `hardware/` altında Markdown dışında bir dosya ya da kontrol scripti değişen push ve PR | ERC, DRC ve kütüphane yolu kontrolü. Yalnız hatalar durdurur. |
| `kicad-diff.yml` | `hardware/` altında Markdown dışında bir dosya değişen push ve PR, ya da elle | İki sürüm arasındaki görsel fark. Çalışma sayfasındaki `kicad-fark` artifact'ında `index.html`. |
| `release.yml` | `<kart>-rev<Harf>` tag'i | Uyarılar dahil kontrol eder, istisnaları listeler, üretim çıktılarını Release'e ekler. |
| `create-issues.yml` | `main`'de `.github/issues/` ya da `.github/issue-updates/` değişince, ya da elle | Issue botu |
| `issue-labeler.yml` | Issue açılınca ya da düzenlenince | Form seçimlerini etikete çevirir. |
| `labels.yml` | `main`'de `.github/labels.yml` değişince, ya da elle | Etiketleri dosyayla eşitler. |
| `lfs-ingest.yml` | `ingest/<ad>` dalına push | LFS nesnesi yükleyemeyen ortamdan gelen 3D modelleri LFS'e çevirip `main`'e alır. |

| Tür | Biçim | Örnek | Ne zaman atılır |
|---|---|---|---|
| Donanım | `<kart>-rev<Harf>` | `devboard-revB`, `node-revA` | Gerber üreticiye gittiği gün |
| Firmware | `fw-<uygulama>-v<büyük>.<küçük>.<yama>` | `fw-node-v0.2.0` | Çalışan bir sürüm çıktığında |
