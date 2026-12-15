# KAN-014 Maskeleme Hattı Çalıştırma Kaydı ve Test Veri Tabanı Tarama Sonucu

> **SENTETİK KANIT.** Ders projesi için üretilmiştir. Hiçbir gerçek kişi verisi içermez.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-014 |
| Kontroller | A.8.11, A.8.33, A.8.31 |
| Risk | RSK-002 |
| Dönem | 01–23.11.2026 |
| Sahip | Onur Demirci (Kalite ve Test Lideri) |
| Bilgi sınıfı | Gizli |

## 1. Maskeleme hattı çalıştırma kaydı

| Çalıştırma | Tarih | Talep eden | Kaynak (müşteri kodu) | Kayıt sayısı | Kontrol betiği | Sonuç |
|---|---|---|---|---|---|---|
| MSK-2611-01 | 04.11.2026 | Test ekibi | M02 | 18.400 | Başarılı | Test ortamına yazıldı |
| MSK-2611-02 | 06.11.2026 | Geliştirme | M05 | 9.250 | **Başarısız**: "hemşire notu" serbest metin alanı kural listesinde yok | Yazılmadı. Kural eklendi |
| MSK-2611-03 | 06.11.2026 | Geliştirme | M05 | 9.250 | Başarılı | Test ortamına yazıldı |
| MSK-2611-04 | 11.11.2026 | Entegrasyon | M07 | 4.100 | Başarılı | Test ortamına yazıldı |
| MSK-2611-05 | 17.11.2026 | Test ekibi | M02 | 18.650 | Başarılı | Test ortamına yazıldı |
| MSK-2611-06 | 20.11.2026 | Geliştirme | M09 | 6.300 | Başarılı | Test ortamına yazıldı |

Kasım ayında 6 çalıştırma yapıldı. 5'i başarılı yazmayla sonuçlandı. 1'i (MSK-2611-02) kontrol betiği tarafından durduruldu ve veri yazılmadı. Aynı veri, düzeltilmiş kuralla aynı gün MSK-2611-03 olarak yeniden işlendi.

## 2. Yetki kontrolü (test adımı 1 ve 2)

| Kontrol | Sonuç |
|---|---|
| Geliştirici ve test rollerindeki 42 hesapta üretim veri tabanı okuma yetkisi | 0 hesap |
| Üretim okuma yetkisi olan servis hesapları | 1 (maskeleme hattı servis hesabı) |
| Test hesabıyla doğrudan kopyalama denemesi (23.11.2026 10:15) | Reddedildi. İzleme alarmı 10:15'te oluştu ve Bilgi Güvenliği Uzmanının ekranına düştü |

## 3. Test ve demo veri tabanları taraması (23.11.2026)

Tarama kuralları:
- Geçerli kontrol hanesine sahip T.C. kimlik numarası ile gerçek ad sözlüğü eşleşmesi
- Gerçek operatör desenli telefon numarası ile gerçek ad eşleşmesi
- Boş olması gereken serbest metin alanlarında 20 karakterden uzun içerik

| Veri tabanı | Ortam | Kayıt sayısı | Kural 1 | Kural 2 | Kural 3 | Sonuç |
|---|---|---|---|---|---|---|
| TDB-01 – TDB-08 | Test | 82.300 (toplam) | 0 | 0 | 0 | Temiz |
| DDB-01 – DDB-04 | Demo | 12.600 (toplam) | 0 | 0 | 0 | Temiz |

## 4. Elle örneklem (25 kayıt)

5 veri tabanından (TDB-02, TDB-05, TDB-07, DDB-01, DDB-03) rastgele 5'er kayıt incelendi. 25/25 kayıtta ad, kimlik no, telefon, adres sentetikti ve serbest metin alanları boştu.

**Doğrulayan:** Selin Aydın, 23.11.2026
