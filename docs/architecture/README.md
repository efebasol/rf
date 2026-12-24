# Sistem şeması

Bütün sistem tek çizimde: solda yazılım (protokol), sağda donanım (devboard revB ve sonraki kartlar).

**[Çizimi Excalidraw'da aç](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Fefebasol%2Frf%2Fmain%2Fdocs%2Farchitecture%2Flora-sistem-semasi.excalidraw)**. Hesap açmak gerekmez. Dosyayı [excalidraw.com](https://excalidraw.com) sayfasına sürükleyerek de açabilirsin.

- Açılınca `Shift+1` bütün çizimi ekrana sığdırır. `Ctrl+F` (Mac'te `⌘F`) ile bölüm başlığı aranır, örneğin "D4".
- Tarayıcıda yarım kalmış başka bir Excalidraw çizimin varsa bağlantı onun yerine geçmek ister ve önce sorar. O çizimi kaydetmeden onaylama.

| Dosya | İçerik |
|---|---|
| [`lora-sistem-semasi.excalidraw`](lora-sistem-semasi.excalidraw) | Çizimin aslı. Değişiklik burada yapılır. |
| [`yazilim.png`](yazilim.png) | Yazılım sütununun resmi |
| [`donanim.png`](donanim.png) | Donanım sütununun resmi |

Çizimi değiştirince iki resmi de yenile: Excalidraw'da sütunu seç, *Export image*, PNG.

## Çizimde ne nerede

| Yazılım | Donanım |
|---|---|
| 0 Yol haritası | D0 Donanım yol haritası |
| 1 Haberleşme yöntemleri | D1 Kart ailesi |
| 2 Kim kiminle konuşur | D2 Devboard: büyük resim |
| 3 Üç senaryo: sıcaklık, bant, valf | D3 Güç ağacı |
| 4 Bir tur (10 sn) | D4 USB köşesi, pin pin |
| 5 Gönderme kuralı (CAD, ALOHA, ACK) | D5 STM32 pin haritası |
| 6 Class A / B / C | D6 Bir radyo bloğu |
| 7 Paket formatı | D7 Header, jumper, LED, buton |
| | D8 Yerleşim, üstten bakış |
| | D9 Kart gelince: sırayla çalıştır |
| | D10 Node ve gateway |

## Hangi bilginin asıl yeri neresi

Çizim anlatmak için var. Bir değer değişince önce asıl yerinde düzeltilir, sonra çizim güncellenir.

| Bilgi | Asıl yeri |
|---|---|
| Pinler, parça değerleri, yerleşim kuralları | [revB listesi](../../hardware/devboard/docs/revb-devboard-listesi.md). M1 bitince pinler `pinmap.md` dosyasına taşınır (#17). |
| Paket formatı ve süreler | Şimdilik çizimin 4. ve 7. bölümü. M0'ın ilk işiyle `protokol.md` dosyasına taşınır. |
| Neden böyle karar verildiği | [Karar defteri](../decisions/README.md) |
| Hedef değerler | [Gereksinimler](../gereksinimler.md) |
| Yapılacak işler | GitHub issue'ları |
