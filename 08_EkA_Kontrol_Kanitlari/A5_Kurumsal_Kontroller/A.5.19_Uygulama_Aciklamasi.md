# A.5.19 Uygulama Açıklaması: Tedarikçi İlişkilerinde Bilgi Güvenliği

**Doküman kodu:** LRV-KUA-02  
**Sürüm:** 1.0  
**Sahip:** İK ve İdari İşler Müdürü (Zeynep Koral, satın alma dahil)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 26.11.2026  
**Gözden geçirme tarihi:** 31.01.2027 (tüm kritik tedarikçiler değerlendirildiğinde)  
**ISO 27001 ilişkisi:** Ek A A.5.19 (A.5.20, A.5.22, A.5.23 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.5.19 |
| Kuruluşa özgü ad | Kritik tedarikçilerin 10 soruluk güvenlik formuyla puanlanması, eşiğe göre karar ve yıllık yeniden değerlendirme |
| Kontrol sahibi | İK ve İdari İşler Müdürü |
| SoA durumu | Uygulanabilir, Kısmen (6 kritik tedarikçiden 4'ü değerlendirildi) |
| Bağlı riskler | RSK-013 (Yüksek, 12 → hedef Orta, 8), RSK-008 |
| Bağlı işleme planı | RIP-013 |
| İlgili belgeler | OPS-001 (değerlendirme yöntemi), REG-010 (tedarikçi değerlendirme kaydı) |

## Seçim dayanağı

- **Risk:** Hiçbir tedarikçi bilgi güvenliği açısından değerlendirilmemişti (RSK-013). Birincil barındırma tek bir kolokasyon sağlayıcısına bağlıdır (DH-10).
- **Yasal ve sözleşmesel:**
  - SMS sağlayıcısı hasta adı ve telefonunu işleyen bir alt işleyendir. KVKK veri işleyen yükümlülükleri ve müşteri veri işleme sözleşmesindeki alt işleyen onayı bu yüzden gereklidir (GRK-01, GRK-08).
  - Tedarikçilerin sözleşmedeki kurallara uyması beklenir (GRK-11).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Kritiklik belirleme | Hasta verisine, üretim ortamına veya kritik hizmete erişen tedarikçi "kritik" sayılır. 6 kritik tedarikçi belirlendi (TED-001..TED-006) |
| Değerlendirme formu | 10 soru, her biri 10 puan. Sorular: bağımsız güvenlik belgesi, erişim kontrolü, olay bildirim süresi, alt tedarikçi yönetimi, veri yerleşimi, yedekleme ve süreklilik, fiziksel güvenlik, personel gizliliği, sözleşme sonu veri iadesi, denetim hakkı |
| Karar eşiği | 70 ve üstü kabul. 50–69 eylem planıyla kabul ve 3 ay sonra yeniden değerlendirme. 50 altında hasta verisine veya kritik hizmete erişim verilmez |
| Süreç | Yeni tedarikçide sözleşme öncesi değerlendirme, mevcutlarda yıllık değerlendirme. Değerlendirmeyi hizmet sahibi müdür yapar, puanlamayı BGYS Yöneticisi gözden geçirir |
| Sözleşme | Kritik tedarikçi sözleşmelerine güvenlik eki eklenir: gizlilik, 24 saat olay bildirimi, alt tedarikçi bildirimi, denetim veya bağımsız rapor, iade ve imha (A.5.20) |
| Üretilen kayıtlar | Değerlendirme formları (KAN-005), tedarikçi değerlendirme kaydı (REG-010) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-005 Kritik tedarikçi güvenlik değerlendirme formları özeti | KAN-005_Tedarikci_Degerlendirme_Formlari_Ozeti.md |

Kanıt **sentetiktir**, tedarikçi adları anonimleştirilmiştir.

## Etkinlik testi

- **Test formu:** A.5.19_Test_Formu.md (26.11.2026)
- **Sonuç:** Değerlendirilen tedarikçiler için **Etkili**
- **Kapsam notu:** Kalan 2 tedarikçi RIP-013 takviminde (Ocak 2027).

## Takip

- TED-005 ve TED-006 Ocak 2027'de değerlendirilecek.
- TED-004'ün eylem planı (veri işleme sözleşmesi ve SMS'te veri minimizasyonu) 25.02.2027'de yeniden değerlendirilecek.
- Kontrol Şubat 2027'de yeniden test edilecek.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Zeynep Koral (İK ve İdari İşler Müdürü) | Taslak | 20.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 25.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 26.11.2026 |
