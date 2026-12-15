# Kontrol Uygulama ve Etkinlik Testi: A.5.19

**Doküman kodu:** LRV-KTF-02  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 26.11.2026  
**Gözden geçirme tarihi:** Şubat 2027 (tüm kritik tedarikçiler değerlendirildikten sonra yeniden test)  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Tedarikçi güvenlik değerlendirmesinin tutarlı uygulanıp uygulanmadığını ve kararların eşiklere uygun verilip verilmediğini değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.5.19
- **Kuruluşa özgü kontrol adı:** Kritik tedarikçilerin 10 soruluk formla puanlanması ve eşiğe göre karar
- **Kontrol sahibi:** İK ve İdari İşler Müdürü (Zeynep Koral)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-013, RSK-008
- **SoA durumu:** Uygulanabilir, Kısmen

## Uygulama tasarımı

- **Puanlama:** Kritik tedarikçiler formla puanlanır. 70 ve üstü kabul, 50–69 eylem planıyla kabul, 50 altı ret.
- **Kayıt:** Eylemler sahipli olarak REG-010'a yazılır.

## Test amacı ve yöntemi

- **Amaç:** Değerlendirilen tedarikçilerde tasarımın ve uygulamanın doğruluğu.
- **Yöntem:**
  - **Yeniden uygulama:** Puanlar formdaki cevaplardan yeniden hesaplandı.
  - **Belge inceleme:** Formların dayandığı belgeler (sertifika, sözleşme, test raporu) kontrol edildi.
  - **Karşılaştırma:** Formlar REG-010 ile karşılaştırıldı.
- **Örneklem:**
  - Değerlendirmesi tamamlanan 4 tedarikçinin tamamı (TED-001..TED-004)
  - Değerlendirilmemiş 2 tedarikçi test kapsamı dışında (adım 5)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | 4 formun 10 sorusunun tamamı cevaplı ve her cevabın dayanağı belirtilmiş | KAN-005 | Uygun. 40/40 cevap dayanaklı |
| 2 | Yeniden hesaplanan puanlar formdaki puanlarla aynı | KAN-005 | Uygun. 78, 74, 85, 61; fark yok |
| 3 | Kararlar eşiğe uygun: TED-001, 002, 003 kabul; TED-004 eylem planıyla kabul | KAN-005, REG-010 | Uygun |
| 4 | TED-004'ün eylem planı REG-010'da sahipli, tarihli ve yeniden değerlendirme tarihi 3 ay içinde | REG-010 | Uygun. Sahip İK ve İdari İşler Müdürü. Eylemler 31.12.2026 ve Ocak 2027. Yeniden değerlendirme 25.02.2027 |
| 5 | Değerlendirilmemiş kritik tedarikçiler (TED-005, TED-006) için tarihli plan var | REG-010, RIP-013 | Uygun (planlı eylem). 15.01.2027 ve 20.01.2027. RIP-013 hedef tarihi 31.01.2027 içinde |

## Değerlendirme

**Sonuç:** Etkili (değerlendirilen tedarikçiler için)

**Gerekçe:**
- **Yöntem:** Değerlendirme yöntemi tutarlı uygulanmış, puanlar yeniden üretilebilir.
- **Kararlar:** Kararlar eşiklere uygun.
- **Zayıf tedarikçi:** En zayıf tedarikçi (TED-004, SMS sağlayıcısı) doğru biçimde eylem planına bağlanmış.
- **Kapsam:** Kalan 2 tedarikçi işleme planı takviminde olduğu için uygunsuzluk sayılmadı. SoA'daki "Kısmen" durumu bu kapsam eksikliğini doğru yansıtıyor.

**Bulgu veya düzeltici faaliyet:** Yok. Kapsam tamamlandıktan sonra Şubat 2027'de yeniden test edilecek.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 26.11.2026 |
| Gözden geçiren | Zeynep Koral (İK ve İdari İşler Müdürü, kontrol sahibi) | Uygun | 26.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 26.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 26.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
