# Kontrol Uygulama ve Etkinlik Testi: A.5.15

**Doküman kodu:** LRV-KTF-01  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 23.11.2026  
**Gözden geçirme tarihi:** 23.11.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Erişim kontrolü kurallarının kullanıcı hesaplarına doğru uygulanıp uygulanmadığını ve matris dışı yetkilerin onaylı ve süreli olup olmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.5.15
- **Kuruluşa özgü kontrol adı:** Rol-yetki matrisine dayalı erişim ve matris dışı yetkiler için süreli onay
- **Kontrol sahibi:** BT Sistem Sorumlusu (Kaan Öztürk)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-001, RSK-007, RSK-019
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **Rol grupları:** Kullanıcılar dizinde yalnız rol gruplarına eklenir. Yetkiler gruplara verilir.
- **Matris dışı yetki:** Varlık sahibi onayı ve bitiş tarihi gerektirir.

## Test amacı ve yöntemi

- **Amaç:** İşletim etkinliği.
- **Yöntem:**
  - **Yapılandırma kontrolü:** Dizin grup üyelikleri ve dosya paylaşımı izinleri dışa aktarıldı.
  - **Karşılaştırma:** Dışa aktarılan yetkiler rol-yetki matrisiyle karşılaştırıldı.
  - **Belge inceleme:** İstisna kaydı.
- **Örneklem:**
  - 90 kullanıcıdan rastgele 15
  - Paylaşımlarda kişiye doğrudan verilmiş yetki taraması (tümü)
  - İK klasörü (tümü)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Örneklemdeki 15 kullanıcının grup üyelikleri rollerine ait matris satırıyla uyumlu | KAN-001 | Uygun. 14/15 tam uyumlu. 1 kullanıcıda (ENT-03) matris dışı kod deposu yazma yetkisi var, ancak onaylı ve süreli istisna (adım 2) |
| 2 | Matris dışı yetkilerin tamamı istisna kaydında, varlık sahibi onaylı ve 90 günü aşmayan bitiş tarihli | KAN-001 | Uygun. İstisna kaydında 3 kayıt var, 3/3 onaylı. Bitiş tarihleri 31.12.2026, 15.01.2027, 31.01.2027 |
| 3 | Dosya paylaşımlarında kişiye doğrudan verilmiş yetki yok | KAN-001 | Uygun. 0 doğrudan yetki |
| 4 | İK klasörüne yalnız 3 kişi erişebiliyor | KAN-001, KAN-002 | Uygun. Grup üyesi 3 kişi (İK ve İdari İşler Müdürü, İK uzmanı, bordro uzmanı) |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:**
- **Rol bazlı yetki:** Rol bazlı yetkilendirme uygulanıyor.
- **İstisnalar:** Matris dışı yetkiler kayıtlı, onaylı ve süreli.
- **Doğrudan yetki:** Kişiye doğrudan yetki verilmemiş.
- **İK klasörü:** RIP-019'un sonucu doğrulandı.
- **Kapsam notu:** Ayrıcalıklı hesap ve ayrılış süreçleri A.8.2 testinde ayrıca değerlendirildi.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 23.11.2026 |
| Gözden geçiren | Kaan Öztürk (BT Sistem Sorumlusu, kontrol sahibi) | Uygun | 23.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 23.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 23.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
