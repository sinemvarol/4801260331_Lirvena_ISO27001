# A.7.11 Uygulama Açıklaması: Destekleyici Altyapı Hizmetleri

**Doküman kodu:** LRV-KUA-08  
**Sürüm:** 1.0  
**Sahip:** Barındırma ve Operasyon Müdürü (Ece Tunalı)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 26.11.2026  
**Gözden geçirme tarihi:** SLA ek maddesi imzalandığında (Mart 2027)  
**ISO 27001 ilişkisi:** Ek A A.7.11 (A.7.5, A.5.30 ile birlikte) ve Amd 1:2024 iklim değerlendirmesi

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.7.11 |
| Kuruluşa özgü ad | Veri merkezi enerji ve soğutma altyapısının sağlayıcı testleri, kabin sıcaklık izlemesi ve sözleşme şartlarıyla güvence altına alınması |
| Kontrol sahibi | Barındırma ve Operasyon Müdürü |
| SoA durumu | Uygulanabilir, Kısmen (SLA ek maddesi müzakerede) |
| Bağlı risk | RSK-008 (iklimle ilgili risk, Orta 8 → hedef Orta 6) |
| Bağlı işleme planı | RIP-008 |
| İlgili gereksinimler | GRK-02 (erişilebilirlik SLA'sı), GRK-05 (müşterinin iklim kaynaklı kesintiye hazırlık beyanı talebi) |

## Seçim dayanağı

- **İklim değerlendirmesi:** Aşırı sıcak dalgaları ve bölgesel enerji kesintileri birincil veri merkezinin soğutma ve enerji altyapısını zorlayabilir (DH-11, RSK-008).
- **Sözleşme:** Bulut müşterilerine aylık %99,5 erişilebilirlik taahhüdü verilmiştir (GRK-02).
- **İlgili taraf:** Bir hastane grubu müşterisi tedarikçiden iklim kaynaklı kesintilere hazırlık beyanı istemektedir (GRK-05).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Sağlayıcı kontrolleri | Çift enerji besleme, UPS, jeneratör, N+1 soğutma. Sağlayıcıdan yıllık UPS deşarj, jeneratör yük ve soğutma kapasite test raporu istenir |
| Lirvena'nın kendi izlemesi | Her kabinde giriş havası sıcaklık sensörü ve iki ayrı enerji hattının durumu izleme sistemine bağlıdır. 27°C üstü 15 dakika sürerse veya bir enerji hattı düşerse alarm oluşur |
| Aşırı sıcak hazırlığı | Meteoroloji turuncu veya kırmızı sıcak uyarısında FKM'ye geçiş için hazırlık seviyesine geçilir (PLN-001) |
| Sözleşme | Ek madde müzakerede: kabin giriş sıcaklığı üst sınırı, enerji ve soğutma kapasitesi taahhüdü, aşırı sıcak senaryosunda bildirim ve hizmet kesintisi tazminatı (paylaşma seçeneği) |
| Sıklık | Sürekli izleme. Yıllık sağlayıcı raporu ve tedarikçi değerlendirmesi (TED-001) |
| Üretilen kayıtlar | Sağlayıcı test raporu özeti, kabin sıcaklık ve enerji alarm kayıtları, SLA ek maddesi taslağı (KAN-013) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-013 Veri merkezi enerji ve soğutma test raporu özeti, kabin izleme özeti ve SLA ek maddesi taslağı | KAN-013_DC_Enerji_ve_Sogutma_Ozeti.md |

Kanıt **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.7.11_Test_Formu.md (26.11.2026)
- **Sonuç:** Uygulanan kısım için **Etkili**
- **Doğrulanan risk:** Test, aşırı sıcak riskinin gerçek olduğunu da doğruladı. Temmuz 2026'da kabin sıcaklığı kısa süreli olarak üst sınırı aştı.

## Takip

- SLA ek maddesine kabin sıcaklık üst sınırının ve tazminatın eklenmesi RIP-008 ile Mart 2027'de tamamlanacak.
- FKM teknik tatbikatı 14.03.2027'de yapılacak.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Ece Tunalı (Barındırma ve Operasyon Müdürü) | Taslak | 19.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 25.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 26.11.2026 |
