# Kontrol Uygulama ve Etkinlik Testi: A.7.11

**Doküman kodu:** LRV-KTF-08  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 26.11.2026  
**Gözden geçirme tarihi:** Mart 2027 (SLA ek maddesi sonrası)  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Destekleyici altyapı kontrolünün, enerji ve soğutma arızası ile aşırı sıcak kaynaklı kesintileri önleme veya fark etmede etkili olup olmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.7.11
- **Kuruluşa özgü kontrol adı:** Veri merkezi enerji ve soğutma güvencesi, kabin izlemesi ve sözleşme şartları
- **Kontrol sahibi:** Barındırma ve Operasyon Müdürü (Ece Tunalı)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-008
- **SoA durumu:** Uygulanabilir, Kısmen

## Uygulama tasarımı

- **Sağlayıcı güvencesi:** Sağlayıcının yedekli enerji ve soğutma altyapısı yıllık test raporuyla doğrulanır.
- **Kendi izleme:** Lirvena kabin sıcaklığını ve enerji hatlarını kendisi izler.
- **Sözleşme:** Sözleşmeye iklim senaryolu ek madde eklenmektedir.

## Test amacı ve yöntemi

- **Amaç:** Tasarım uygunluğu ve son 12 ayın işletim etkinliği.
- **Yöntem:**
  - **Belge inceleme:** Sağlayıcı test raporu ve sözleşme taslağı.
  - **Kayıt sorgusu:** Kabin sıcaklık ve enerji alarm geçmişi (Aralık 2025 – Kasım 2026).
  - **Yeniden uygulama:** İzleme sisteminde sıcaklık eşiği bir test sensöründe düşürülerek alarmın üretilip üretilmediği denendi.
- **Örneklem:** Ekim 2026 sağlayıcı test raporunun tamamı; 12 aylık alarm geçmişinin tamamı.

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Sağlayıcının son 12 ay içinde UPS, jeneratör ve soğutma testi yapılmış ve sonuçlar başarılı | KAN-013 | Uygun. Ekim 2026: UPS deşarj 18 dakika (gereksinim en az 15), jeneratör yük testi 2 saat başarılı, soğutma N+1 doğrulandı |
| 2 | Kabinlerde sıcaklık ve enerji hattı izlemesi açık, alarm eşiği 27°C ve 15 dakika | KAN-013 | Uygun. 3 kabinde 6 sensör ve 6 enerji hattı izleniyor |
| 3 | Test alarmı üretiliyor ve nöbetçiye ulaşıyor | KAN-013 | Uygun. Test sensöründe eşik düşürüldü, alarm 16 dakika sonra (eşik süresi + 1 dakika) üretildi ve nöbet telefonuna ulaştı |
| 4 | Son 12 ayda oluşan alarmlar kayıtlı ve değerlendirilmiş | KAN-013 | Uygun. 2 sıcaklık alarmı (Temmuz 2026, toplam 3 saat 10 dakika, en yüksek 28,1°C) ve 1 enerji hattı alarmı (Mart 2026, 40 dakika, ikinci hat devrede kaldı). Hiçbirinde hizmet kesintisi olmadı, hepsi sağlayıcıya bildirilmiş ve yanıtlanmış |
| 5 | Sağlayıcı sözleşmesinde kabin sıcaklık üst sınırı ve aşırı sıcak senaryosu tanımlı | KAN-013 | Kapsam dışı (planlı eylem). Mevcut sözleşmede yok. Ek madde taslağı hazır, sağlayıcıyla müzakere sürüyor (RIP-008). Uygunsuzluk sayılmadı |

## Değerlendirme

**Sonuç:** Etkili (uygulanan kısım için)

**Gerekçe:**
- **Sağlayıcı altyapısı:** Yedekli altyapı test raporuyla doğrulandı.
- **Kendi izleme:** Lirvena'nın izlemesi çalışıyor ve alarmlar değerlendirilmiş.
- **Riskin teyidi:** Temmuz 2026'daki iki sıcaklık alarmı, iklimle ilgili riskin (RSK-008) gerçek olduğunu gösteriyor. Kesinti olmaması mevcut yedekliliğin yeterli olduğunu gösteriyor, ancak sağlayıcının sıcaklık taahhüdü sözleşmede olmadığı için risk paylaşımı henüz sağlanmadı.

**Bulgu veya düzeltici faaliyet:** Yok. Temmuz alarmları, RSK-008'in olasılık gerekçesine ve RIP-008 müzakeresine (sıcaklık üst sınırı 27°C, aşımda bildirim ve tazminat) girdi olarak verildi. Bu sonuç GRK-05 kapsamında müşteriye verilecek hazırlık beyanında kullanılacak.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 26.11.2026 |
| Gözden geçiren | Ece Tunalı (Barındırma ve Operasyon Müdürü, kontrol sahibi) | Uygun | 26.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 26.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 26.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
