# Kontrol Uygulama ve Etkinlik Testi: A.8.11

**Doküman kodu:** LRV-KTF-10  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 23.11.2026  
**Gözden geçirme tarihi:** 23.11.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Veri maskeleme kontrolünün test ortamında gerçek hasta verisi bulunmasını önlemede etkili olup olmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.8.11
- **Kuruluşa özgü kontrol adı:** Üretimden test ortamına aktarılan verinin otomatik maskeleme hattından geçirilmesi ve aylık tarama
- **Kontrol sahibi:** Kalite ve Test Lideri (Onur Demirci)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-002
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **Teknik engel:** Doğrudan üretim kopyası yetkisi kaldırılmıştır.
- **Maskeleme:** Veri yalnız maskeleme hattından geçerek test ortamına yazılır. Hattın kontrol betiği maskeleme başarısız olursa yazmayı engeller.
- **Tarama:** Tüm test ve demo veri tabanları aylık taranır.

## Test amacı ve yöntemi

- **Amaç:** Tasarım uygunluğu ve Kasım 2026 işletim etkinliği.
- **Yöntem:**
  - **Yapılandırma kontrolü:** Veri tabanı yetkileri.
  - **Yeniden uygulama:**
    - Tarama betiğinin testi yapan kişi tarafından bağımsız olarak çalıştırılması
    - Rastgele kayıtların elle incelenmesi
    - Engelleme denemesi: bir test hesabıyla üretimden kopyalama girişimi
- **Örneklem:**
  - Test ve demo segmentindeki 12 veri tabanının tamamı
  - Elle inceleme için rastgele seçilen 5 veri tabanından 5'er kayıt (25 kayıt)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Geliştirici ve test rollerinde üretim veri tabanlarına okuma/kopyalama yetkisi yok | KAN-014 | Uygun. 42 hesabın hiçbirinde üretim okuma yetkisi yok, yalnız maskeleme hattı servis hesabında var |
| 2 | Test hesabıyla üretimden doğrudan kopyalama denemesi reddedilir | KAN-014 | Uygun. Deneme yetki hatasıyla reddedildi ve izleme alarmı oluştu |
| 3 | Kontrol betiği maskeleme hatasında yazmayı durduruyor; yazılan her çalıştırmada tüm kontroller geçiyor | KAN-014 | Uygun. 6 çalıştırmanın 5'i başarılı yazma. 1'inde (MSK-2611-02) betik maskelenmemiş bir serbest metin alanını yakalayıp yazmayı durdurdu; kural düzeltilip aynı gün yeniden çalıştırıldı (MSK-2611-03) |
| 4 | Bağımsız taramada 12 veri tabanında gerçek veri deseni (geçerli T.C. kimlik no ile gerçek isim eşleşmesi, gerçek telefon deseni) yok | KAN-014 | Uygun. 0 eşleşme |
| 5 | Elle incelenen 25 kayıtta ad, kimlik no, iletişim bilgisi ve serbest metin maskeli | KAN-014 | Uygun. 25/25 |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:**
- **Teknik engel:** Doğrudan kopyalama yolu kapalı ve denendiğinde alarm üretiyor.
- **Hat kontrolü:** Kontrol betiği hatalı maskelemeyi yakalamış, yani kontrol kendi hatasını önleyecek biçimde tasarlanmış.
- **Tarama:** Bağımsız tarama ve elle örneklem gerçek veri bulmadı.
- **Hedef:** HDF-04 Kasım değeri 0 doğrulandı.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 23.11.2026 |
| Gözden geçiren | Onur Demirci (Kalite ve Test Lideri, kontrol sahibi) | Uygun | 23.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 23.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 23.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
