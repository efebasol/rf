# 0004 — Gateway'de iki radyo, havada iki kanal

**Tarih:** 24 Aralık 2026
**Durum:** kabul, devboard'da ölçülecek

**Neden:** Slave'ler Kanal U'dan, gateway Kanal D'den konuşur. Radyo-U aralıksız dinler. Radyo-D beacon'ı, komutları ve ACK'leri yollar, komuttan sonra kısa süre cevabı bekler. Böylece bir slave kendi slotunda veri yollarken gateway aynı anda başka bir slave'e "DUR" diyebilir.

**Alternatifler:**
- Tek radyo, tek kanal: herkes sırayla konuşur, komut slotların bitmesini bekler (en çok 0,7 sn). 24 Aralık'ta önerildi, seçilmedi.
- Çok kanallı alıcı (SX1302): onlarca node olursa yeniden düşünülür.

**Sonuç / bedeli:**
- Gateway kartında iki modül ve iki anten olur.
- Radyo-D gönderirken birkaç santim ötesindeki Radyo-U zayıf paketleri kaçırabilir. Bu henüz ölçülmedi.
- Her slave'in tek radyosu var. Kendi slotunda yollarken Kanal D'yi duymaz, gateway o an ona komut yollamaz.

**Nasıl ölçülecek:** Uzaktaki ikinci kart 868,1 MHz'te zayıf paket yollar. Devboard'daki RF1 aynı anda 869,5 MHz'te −9 dBm ile gönderir, RF2'nin kaçırdığı paketler sayılır. Aynı karttaki iki antende −9 dBm geçilmez, alıcının girişi zarar görebilir. Daha yüksek güç, antenler ayrılınca denenir. Kayıp çıkarsa seçenekler: antenleri uzaklaştırmak, alıcının önüne filtre koymak, slotlar sırasında Radyo-D'yi susturmak.
