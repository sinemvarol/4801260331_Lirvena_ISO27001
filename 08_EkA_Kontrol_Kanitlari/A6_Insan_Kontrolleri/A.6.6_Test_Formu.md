# Kontrol Uygulama ve Etkinlik Testi: A.6.6

**Doküman kodu:** LRV-KTF-06  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 24.11.2026  
**Gözden geçirme tarihi:** 24.11.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Gizlilik taahhütnamesi kontrolünün hasta verisine erişen tüm personeli kapsayıp kapsamadığını ve güncel tutulup tutulmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.6.6
- **Kuruluşa özgü kontrol adı:** Gizlilik taahhütnamesi: işe girişte imza, iki yılda bir yenileme, ayrılışta hatırlatma
- **Kontrol sahibi:** İK ve İdari İşler Müdürü (Zeynep Koral)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-005
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **İmza ve yenileme:** Her çalışan ve uzun süreli yüklenici taahhütnameyi imzalar. İmza iki yılda bir veya metin değişince yenilenir.
- **Erişim koşulu:** İmzasız kişiye hesap açılmaz.

## Test amacı ve yöntemi

- **Amaç:** Kapsam tamlığı ve güncellik.
- **Yöntem:**
  - **Örneklem:** Takip listesinden örneklem seçildi.
  - **Belge inceleme:** İmzalı asıllar arşivden çekilerek listeyle karşılaştırıldı.
  - **Karşılaştırma:** Son 3 ayda işe girenlerin hesap açılış tarihi imza tarihiyle karşılaştırıldı.
- **Örneklem (25 kişi):**
  - Hasta verisine erişim riski en yüksek olduğu için destek ekibinin tamamı (18)
  - Diğer birimlerden rastgele 6 kişi
  - Eylül-Kasım 2026'da işe giren 2 kişi (biri destek ekibinde olduğu için toplam 25)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Örneklemdeki 25 kişinin tamamının imzalı taahhütnamesi var | KAN-011 | Uygun. 25/25 |
| 2 | Destek ekibinin tamamı 2026 sürümünü imzalamış | KAN-011 | Uygun. 18/18 (RIP-005 kapsamında 14 kişi Kasım 2026'da yeniledi, 4 kişi zaten 2026 sürümüyle işe girmişti) |
| 3 | İmza tarihleri iki yıldan eski değil | KAN-011 | Uygun. En eski imza 15.01.2025 |
| 4 | Yeni çalışanların hesapları imzadan sonra açılmış | KAN-011 | Uygun. 2/2. İmza ve hesap açılışı aynı gün, imza saati daha önce |
| 5 | Listede seçilen 5 kayıt imzalı asıllarla uyumlu | KAN-011 | Uygun. 5/5 arşivdeki asılla aynı tarih ve sürüm |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:**
- **Kapsam:** Örneklemin tamamında taahhütname mevcut ve güncel.
- **En riskli grup:** Destek ekibi 2026 sürümüne geçmiş.
- **İşe giriş:** İşe girişteki "imzasız hesap açılmaz" koşulu uygulanıyor.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 24.11.2026 |
| Gözden geçiren | Zeynep Koral (İK ve İdari İşler Müdürü, kontrol sahibi) | Uygun | 24.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 24.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 24.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
