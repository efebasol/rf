# 0004 — Gateway'de tek radyo, havada tek kanal

**Tarih:** 24 Aralık 2026
**Durum:** kabul, devboard'da ölçülecek

**Neden:** İlk planda gateway'de iki radyo vardı: biri 868,1 MHz'te dinlerken öbürü 869,5 MHz'te gönderecekti. İki anten aynı kutuda yan yana durunca gönderen radyo, dinleyeni sağır eder. 22 dBm'de alıcının girişine gelen güç SX1262'nin mutlak sınırına (+10 dBm) yaklaşabilir. Tek radyoyla herkes sırayla konuşur, iki radyonun birbirini bozması diye bir sorun kalmaz.

**Alternatifler:**
- İki radyo, iki kanal: antenler birbirinden metrelerce uzağa konursa çalışabilir. Kutu, kablo ve maliyet artar.
- Çok kanallı alıcı (SX1302): onlarca node olursa yeniden düşünülür.

**Sonuç / bedeli:** Bir turun sırası şöyle: beacon, komut penceresi, S1–S10 slotları, sonra alarmlar ve anında komutlar. Gateway gönderirken kimseyi duymaz. Komut penceresinde önce beslemeli alıcının, sonra pillilerin komutu gider. Böylece beslemeli alıcıya giden komut en fazla slotların süresi kadar, 0,7 saniye bekler.

**Nasıl ölçülecek:** Uzaktaki ikinci kart zayıf paket yollarken devboard'daki RF1 başka bir frekansta −9 dBm ile gönderir, RF2'nin kaçırdığı paketler sayılır. Bu güçte bile kayıp varsa 22 dBm'de iki radyo hiç birlikte çalışmaz. Aynı karttaki iki antende −9 dBm geçilmez, alıcının girişi zarar görebilir.
