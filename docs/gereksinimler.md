# Gereksinimler

Sistemin tutması gereken sayılar. Kod, test ve çizim bu tabloya bakar. Boş olanlar henüz kararlaştırılmadı.

| No | Ne | Değer | Nasıl kontrol edilir |
|---|---|---|---|
| G1 | Bir gateway'in konuştuğu node sayısı | 10 | M0 simülasyonu, sonra Faz 2'de beş radyoyla |
| G2 | Bir turun süresi | 10 sn | M0 simülasyonu |
| G3 | Beslemeli alıcıya komut (bant gibi) | kayıp yoksa 1 sn içinde | M0 simülasyonu, Faz 1'de kartta |
| G4 | Pilli alıcıya komut (vana gibi) | kayıp yoksa yaklaşık 10 sn içinde | M0 simülasyonu, Faz 1'de kartta |
| G5 | Tekrar eden komut | %20 kayıpta 1000 komutun hiçbiri iki kez uygulanmaz | M0 testi |
| G6 | Slot çakışması | 10 node ile 1 saatte sıfır | M0 simülasyonu |
| G7 | Bağlantı kopunca | Alıcı son beacon'dan 60 sn sonra güvenli duruma geçer | M0 testi, Faz 2'de gateway kapatılarak |
| G8 | Paketlerin ulaşma oranı | İki ayrı kart arasında, zayıf sinyalde 1000 paketin %99'u ACK alır | Faz 1 |
| G9 | Yayın | 869,4–869,65 MHz, en çok 500 mW ERP, en çok %10 doluluk | Hesap ve Faz 1 ölçümü |
| G10 | Sahte ya da tekrar yollanan komut | Reddedilir | Faz 3 testi |
| G11 | Acil durdurma | Kablolu hatta, LoRa'da değil | [Karar 0003](decisions/0003-acil-durdurma-kablolu.md) |
| G12 | Pilli vana node'unun pil ömrü | *kararlaştırılmadı*. Hesap: 2.400 mAh ile yaklaşık 3 yıl, vana motoru hariç. | Faz 1'de akım ölçümü |
| G13 | Menzil | *kararlaştırılmadı* | Faz 1 menzil testi |
| G14 | Çalışma sıcaklığı ve kutu koruma sınıfı | *kararlaştırılmadı* | Node ve gateway kartından önce |
