# Kontrol Uygulama ve Etkinlik Testi: A.5.34

**Doküman kodu:** LRV-KTF-04  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 27.11.2026  
**Gözden geçirme tarihi:** Nisan 2027 (sözleşme programı tamamlandıktan sonra yeniden test)  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Kişisel verilerin korunması kontrolünün sözleşme ve envanter ayağının doğru uygulanıp uygulanmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.5.34
- **Kuruluşa özgü kontrol adı:** Veri işleme sözleşmeleri, kişisel veri işleme envanteri ve kişisel sağlık verileri politikası
- **Kontrol sahibi:** Hukuk ve KVKK Sorumlusu (Leyla Sezer)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-012, RSK-002
- **SoA durumu:** Uygulanabilir, Kısmen

## Uygulama tasarımı

- **Sözleşme:** Her müşteriyle 6 asgari maddeyi içeren veri işleme sözleşmesi yapılır.
- **Envanter:** İşleme faaliyetleri envanterde tutulur.
- **Politika:** POL-004 kuralları uygulanır.

## Test amacı ve yöntemi

- **Amaç:** İmzalı sözleşmelerin içerik doğruluğu, envanterin tamlığı ve durum listesinin güvenilirliği.
- **Yöntem:**
  - **Belge inceleme:** İmzalı sözleşme asılları incelendi.
  - **Karşılaştırma:** Durum listesi ile sözleşme arşivi; envanter ile varlık envanteri (REG-007) ve tedarikçi kaydı (REG-010).
- **Örneklem:**
  - 19 imzalı sözleşmeden rastgele 5 (2'si Kasım 2026'da yenilenen)
  - Envanterin tamamı (9 faaliyet)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Örneklemdeki 5 sözleşmenin tamamında 6 asgari madde var | KAN-006 | Uygun. 5/5 sözleşmede 6/6 madde |
| 2 | Durum listesindeki imza tarihleri arşivdeki asıllarla aynı | KAN-006 | Uygun. 5/5 |
| 3 | Envanterde hasta verisi işleyen her sistem (varlık envanterinde "çok gizli" olanlar) bir faaliyetle karşılanıyor | KAN-007, REG-007 | Uygun. VAR-002, VAR-003, VAR-006, VAR-014 ve destek oturumları envanterde karşılanıyor |
| 4 | Envanterdeki alt işleyenler tedarikçi kaydıyla tutarlı | KAN-007, REG-010 | Uygun. SMS sağlayıcısı (TED-004) ve veri merkezleri (TED-001, TED-002) envanterde alt işleyen olarak yazılı |
| 5 | İmzasız 7 müşteri için tarihli takip planı var | KAN-006, RIP-012 | Uygun (planlı eylem). Her biri için görüşme tarihi ve sorumlu var, son tarih 31.03.2027 |

## Değerlendirme

**Sonuç:** Etkili (imzalı sözleşmeler ve envanter için)

**Gerekçe:**
- **Sözleşme içeriği:** Standart sözleşme gerekli maddeleri eksiksiz içeriyor ve imzalı örneklerde değiştirilmeden kullanılmış.
- **Envanter:** Hasta verisi işleyen sistemleri ve alt işleyenleri tam olarak yansıtıyor.
- **Kapsam:** 7 müşteri işleme planı takviminde olduğu için uygunsuzluk sayılmadı; SoA "Kısmen" durumu bunu yansıtıyor.
- **Gözlem:** SMS alt işleyeni için müşteri onayı mevcut sözleşmelerde açıkça yer almıyor. Bu konu zaten TED-004 eylem planında olduğu için ayrıca bulgu açılmadı.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 27.11.2026 |
| Gözden geçiren | Leyla Sezer (Hukuk ve KVKK Sorumlusu, kontrol sahibi) | Uygun | 27.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 27.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 27.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
