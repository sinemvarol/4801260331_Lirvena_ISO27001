# A.8.13 Uygulama Açıklaması: Bilgi Yedekleme

**Doküman kodu:** LRV-KUA-11  
**Sürüm:** 1.0  
**Sahip:** Barındırma ve Operasyon Müdürü (Ece Tunalı)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 27.11.2026  
**Gözden geçirme tarihi:** Değiştirilemez yedek devreye alındığında (Şubat 2027)  
**ISO 27001 ilişkisi:** Ek A A.8.13 (A.8.14 ve A.5.30 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.8.13 |
| Kuruluşa özgü ad | Şifreli, iki sahaya kopyalanan yedekler ve aylık rastgele geri yükleme testi |
| Kontrol sahibi | Barındırma ve Operasyon Müdürü |
| SoA durumu | Uygulanabilir, Kısmen (değiştirilemez kopya Ocak 2027) |
| Bağlı riskler | RSK-004 (fidye yazılımı), RSK-015 (test edilmemiş yedekler) |
| Bağlı işleme planları ve hedef | RIP-004, RIP-015, HDF-03 |
| İlgili prosedür | PRC-003, PLN-001 |

## Seçim dayanağı

- **Sözleşme:** Bulut müşterilerine RTO 4 saat ve RPO 1 saat taahhüdü verilmiştir (GRK-02).
- **Risk:**
  - 2025'teki tek geri yükleme denemesinde bir yedek bozuk çıkmıştır (RSK-015).
  - Fidye yazılımı yedekleri de şifreleyebilir (RSK-004, DH-04).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Yedekleme | Bulut müşteri veri tabanlarında 15 dakikada bir işlem günlüğü ve günlük tam yedek. Yedekler şifreli, 35 gün saklanır, Ankara FKM sahasına kopyalanır (PRC-003) |
| Değiştirilemez kopya | Ayrı kimlik alanında 14 gün silinemez kopya. Tasarım ve satın alma tamamlandı, devreye alma Ocak 2027 (KAN-016) |
| İzleme | Sistem uzmanı her iş günü yedek iş raporunu kontrol eder. Başarısız iş aynı gün yeniden çalıştırılır |
| Geri yükleme testi | Her ayın ilk haftası rastgele seçilen bir bulut müşterisinin yedeği izole ağa geri yüklenir. Süre ölçülür, kayıt sayısı ve sağlama değeriyle bütünlük doğrulanır, uygulama açılış testi yapılır, test sonunda veri silinir |
| Sorumlular | Sistem uzmanı (uygulama), Kalite ve Test Lideri (uygulama düzeyinde doğrulama), Barındırma ve Operasyon Müdürü (onay) |
| Üretilen kayıtlar | Günlük yedek raporu, geri yükleme test kaydı (KAN-015), değiştirilemez yedek tasarım kaydı (KAN-016) |
| Ölçüm | KPI-04 Geri yükleme testi başarı oranı (hedef %100), yedek işi başarı oranı (hedef %99 veya üstü) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-015 Aylık geri yükleme testi kayıtları | KAN-015_Geri_Yukleme_Testi_Kaydi.csv |
| KAN-016 Değiştirilemez yedek tasarım ve devreye alma kaydı | KAN-016_Degistirilemez_Yedek_Tasarim_Kaydi.md |

Kanıtlar **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.8.13_Test_Formu.md (27.11.2026)
- **Sonuç:** Uygulanan kısım için **Etkili**
- **Kapsam notu:** Değiştirilemez kopya henüz devrede olmadığı için test kapsamı dışında kaldı.

## Takip

- RIP-004 kapsamında değiştirilemez kopya Ocak 2027'de devreye alınacak.
- Devreye alındıktan sonra kontrol yeniden test edilecek (Şubat 2027).
- Aylık test sonuçları KPI-04 ile izlenir.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Ece Tunalı (Barındırma ve Operasyon Müdürü) | Taslak | 20.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 26.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 27.11.2026 |
