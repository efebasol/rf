---
issue: 24
replace_body: true
---
### Alan

Protokol

### Kart

kart bağımsız

### Ne yapılacak

Node ve gateway kartlarının çizimine başlamadan önce protokolün devboard'larda kanıtlanması gereken noktalar. Protokol oturmadan yeni kart çizmek, MCU'yu ve kart ihtiyaçlarını tahminle seçmek demek. Bu kriterler sağlanınca node (9. bölüm) ve gateway (10. bölüm) issue'ları açılır.

### Yapılacaklar

- [ ] Paket yapısı, ACK ve tekrar gönderme iki ayrı kart arasında çalışıyor
- [ ] Kart resetlenince ya da paket kaybolunca sistem kendi toparlanıyor
- [ ] Farklı mesafeler için paket kaybı, RSSI ve SNR kaydı var
- [ ] Flash, RAM, pin ihtiyacı ve uyku süresi ölçüldü

### Ne zaman bitmiş sayılır

Dört kriter de sağlandı, node ve gateway kartının çizimine geçilebilir.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #23

### Öncelik

Düşük
