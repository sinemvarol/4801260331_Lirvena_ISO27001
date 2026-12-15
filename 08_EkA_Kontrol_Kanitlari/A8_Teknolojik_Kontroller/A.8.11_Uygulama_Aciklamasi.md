# A.8.11 Uygulama Açıklaması: Veri Maskeleme

**Doküman kodu:** LRV-KUA-10  
**Sürüm:** 1.0  
**Sahip:** Kalite ve Test Lideri (Onur Demirci)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 23.11.2026  
**Gözden geçirme tarihi:** 23.11.2027  
**ISO 27001 ilişkisi:** Ek A A.8.11 (A.8.33 ve A.8.31 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.8.11 |
| Kuruluşa özgü ad | Üretimden test ortamına aktarılan verinin otomatik maskeleme hattından geçirilmesi ve test veri tabanlarının aylık taranması |
| Kontrol sahibi | Kalite ve Test Lideri |
| SoA durumu | Uygulanabilir, Uygulandı |
| Bağlı risk | RSK-002 (Yüksek, 16 → hedef Düşük, 4) |
| Bağlı işleme planı ve hedef | RIP-002, HDF-04 |
| İlgili politika ve prosedürler | POL-004, PRC-001 |

## Seçim dayanağı

- **Risk:** Son 12 ayda test ortamında iki kez maskelenmemiş müşteri kopyası bulundu (RSK-002, İH-09).
- **Yasal:** Hasta verisi özel nitelikli kişisel veridir (GRK-06, GRK-08). Test amacıyla gerçek veri kullanımı, veri işleme sözleşmesindeki amaç sınırlamasına da aykırıdır (GRK-01).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Teknik ayar | Üretim veri tabanlarından test segmentine doğrudan kopyalama yetkisi tüm geliştirici ve test hesaplarından kaldırıldı. Aktarım yalnız maskeleme hattının servis hesabı üzerinden yapılabilir |
| Maskeleme kuralları | Ad-soyad sentetik isim sözlüğüyle; T.C. kimlik no geçerli algoritmaya uyan sahte numarayla; telefon, adres ve e-posta tutarlı sahte değerlerle değiştirilir. Tanı kodları ve tarihler 0–30 gün kaydırılarak korunur (test senaryolarının çalışması için). Serbest metin alanları (epikriz, not) tamamen boşaltılır |
| Süreç | Test verisi talebi Kalite ve Test Lideri onayıyla açılır. Hattı Barındırma ekibi çalıştırır. Hat çıktısını otomatik kontrol betiği doğrular, betik başarısız olursa veri test ortamına yazılmaz |
| Sıklık | Talep üzerine (Kasım 2026'da 6 çalıştırma). Tüm test ve demo veri tabanlarının taraması her ayın ilk iş günü |
| Üretilen kayıtlar | Hat çalıştırma kaydı, kontrol betiği sonucu, aylık tarama raporu (KAN-014) |
| Ölçüm | HDF-04: aylık taramada maskelenmemiş kayıt içeren test veri tabanı sayısı (hedef 0) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-014 Maskeleme hattı çalıştırma kaydı ve test veri tabanı tarama sonucu (Kasım 2026) | KAN-014_Maskeleme_ve_Test_Veri_Tabani_Taramasi.md |

Kanıt **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.8.11_Test_Formu.md (23.11.2026)
- **Sonuç:** **Etkili**

## Takip

- Yeniden test 23.11.2027'de yapılacak.
- Aylık tarama sonuçları HDF-04 ile izlenir.
- Maskelenmemiş veri bulunursa PRC-004'e göre olay kaydı açılır.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Onur Demirci (Kalite ve Test Lideri) | Taslak | 18.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 22.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 23.11.2026 |
