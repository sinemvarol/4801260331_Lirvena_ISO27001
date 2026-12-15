# A.5.34 Uygulama Açıklaması: Kişisel Verilerin Gizliliği ve Korunması

**Doküman kodu:** LRV-KUA-04  
**Sürüm:** 1.0  
**Sahip:** Hukuk ve KVKK Sorumlusu (Leyla Sezer)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 27.11.2026  
**Gözden geçirme tarihi:** 31.03.2027 (tüm müşterilerle sözleşme tamamlandığında)  
**ISO 27001 ilişkisi:** Ek A A.5.34 (A.5.31, A.5.12 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.5.34 |
| Kuruluşa özgü ad | Veri işleyen rolüne uygun veri işleme sözleşmeleri, kişisel veri işleme envanteri ve kişisel sağlık verileri politikası |
| Kontrol sahibi | Hukuk ve KVKK Sorumlusu |
| SoA durumu | Uygulanabilir, Kısmen (26 müşteriden 19'unda imzalı veri işleme sözleşmesi) |
| Bağlı riskler | RSK-012 (Yüksek, 12 → hedef Orta, 6), RSK-002 |
| Bağlı işleme planı | RIP-012 |
| İlgili gereksinimler | GRK-01, GRK-06, GRK-08 |
| İlgili politika | POL-004 |

## Seçim dayanağı

- **Yasal:**
  - Hasta verisi özel nitelikli kişisel veridir.
  - Lirvena müşteri hastaneler adına veri işleyendir. KVKK ve Kişisel Sağlık Verileri Hakkında Yönetmelik kapsamında teknik ve idari tedbirler beklenir (GRK-06, GRK-08).
- **Sözleşme:** Müşteriler hasta verisinin yalnız talimatla işlenmesini ve yükümlülüklerin yazılı olmasını bekler (GRK-01).
- **Risk:** 26 müşteriden 11'inin eski sözleşmesinde veri işleme eki yoktu (RSK-012).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Veri işleme sözleşmesi | Standart sözleşmede 6 asgari madde: işleme amacı ve talimat, teknik ve idari tedbirler, 24 saat ihlal bildirimi, alt işleyenlerin müşteri onayıyla kullanılması, sözleşme sonunda iade ve imha, müşterinin denetim hakkı |
| Yenileme programı | Eski sözleşmeli 11 müşteriyle satış ekibi ve Hukuk birlikte görüşüyor. Kasım sonu itibarıyla 4'ü imzaladı, 7'si bekliyor (hedef 31.03.2027) |
| Kişisel veri işleme envanteri | Lirvena'nın veri işleyen ve veri sorumlusu olarak yürüttüğü 9 işleme faaliyeti: kategori, amaç, saklama süresi, alıcılar ve alt işleyenler, tedbir referansları |
| Politika | POL-004: sınıflandırma şeması, test ortamında gerçek veri yasağı, yurt içinde saklama, 24 saat bildirim, saklama ve imha |
| Sıklık | Envanter yılda bir ve yeni işleme faaliyetinde güncellenir. Sözleşme durum listesi aylık güncellenir |
| Üretilen kayıtlar | Sözleşme durum listesi (KAN-006), veri işleme envanteri (KAN-007) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-006 Veri işleme sözleşmesi durum listesi | KAN-006_Veri_Isleme_Sozlesmesi_Durum_Listesi.csv |
| KAN-007 Kişisel veri işleme envanteri özeti | KAN-007_Kisisel_Veri_Isleme_Envanteri.csv |

Kanıtlar **sentetiktir**, müşteriler kodla anonimleştirilmiştir.

## Etkinlik testi

- **Test formu:** A.5.34_Test_Formu.md (27.11.2026)
- **Sonuç:** İmzalı sözleşmeler ve envanter için **Etkili**
- **Kapsam notu:** Kalan 7 müşteri RIP-012 takviminde.

## Takip

- 7 müşteriyle sözleşme yenileme 31.03.2027'ye kadar tamamlanacak.
- SMS alt işleyeni için müşteri onayları veri işleme sözleşmesi eki ile alınacak (TED-004 eylem planı).

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Leyla Sezer (Hukuk ve KVKK Sorumlusu) | Taslak | 20.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 26.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 27.11.2026 |
