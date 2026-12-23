---
issue: 24
replace_body: true
milestone: M5 Node/gateway'e geçiş
milestone_desc: Protokolün devboard'larda kanıtlanması. Kapı: #24.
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

### Bağlı issue'lar

#22, #23

### Öncelik

Düşük
