# A.5.15 Uygulama Açıklaması: Erişim Kontrolü

**Doküman kodu:** LRV-KUA-01  
**Sürüm:** 1.0  
**Sahip:** BT Sistem Sorumlusu (Kaan Öztürk)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 23.11.2026  
**Gözden geçirme tarihi:** 23.11.2027  
**ISO 27001 ilişkisi:** Ek A A.5.15 (A.5.18, A.8.3 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.5.15 |
| Kuruluşa özgü ad | Rol-yetki matrisine dayalı erişim kuralları ve matris dışı yetkiler için süreli onay |
| Kontrol sahibi | BT Sistem Sorumlusu |
| SoA durumu | Uygulanabilir, Uygulandı |
| Bağlı riskler | RSK-001, RSK-007, RSK-019 |
| Bağlı işleme planları | RIP-001, RIP-019 |
| İlgili politika ve prosedürler | POL-002, PRC-006 |

## Seçim dayanağı

- **Risk:**
  - Hızlı büyüme nedeniyle yetkiler kişiye göre verilmiş ve birikmiştir (İH-01).
  - İK klasörüne görev değiştirmiş 9 kişinin erişebildiği görülmüştür (RSK-019).
  - Uzaktan destek ortak hesapla yürütülmüştür (RSK-001).
- **Sözleşme ve yasal:** Hasta verisine erişimin iş gereğiyle sınırlı olması (GRK-01, GRK-06).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Kural seti | POL-002 Erişim Kontrolü Politikası: kişiye özel hesap, iş gereği kadar yetki, MFA, ayrıcalıklı erişim, yaşam döngüsü ve gözden geçirme kuralları |
| Rol-yetki matrisi | 13 rol için 8 sistemdeki yetki düzeyi (KAN-001). Dizin hizmetinde her rol bir gruba karşılık gelir. Yeni çalışan yalnız rol grubuna eklenir |
| Matris dışı yetki | Varlık sahibinin yazılı onayı ve en çok 90 günlük bitiş tarihiyle verilir, istisna kaydına yazılır |
| Teknik ayar | Dosya paylaşımlarında ve uygulamalarda yetki yalnız gruplara verilir, kişiye doğrudan yetki verilmez. İK klasörü 3 kişilik ayrı gruba bağlandı (RIP-019) |
| Sıklık | Talep bazında (hesap açma, değişiklik). Matrisin kendisi yılda bir gözden geçirilir. Erişim hakları üç ayda bir (KAN-002) |
| Üretilen kayıtlar | Rol-yetki matrisi, erişim talepleri, istisna kaydı, gözden geçirme tutanağı |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-001 Rol-yetki matrisi (sürüm 1.0, 01.11.2026) | KAN-001_Rol_Yetki_Matrisi.csv |
| KAN-002 Q4-2026 erişim hakları gözden geçirme tutanağı | ../A8_Teknolojik_Kontroller/KAN-002_Erisim_Gozden_Gecirme_Tutanagi.md |

Kanıtlar **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.5.15_Test_Formu.md (23.11.2026)
- **Sonuç:** **Etkili**

## Takip

Yeniden test 23.11.2027'de yapılacak. Ayrıcalıklı hesaplara ilişkin bulgular A.8.2 testinde ve DUF-001'de ele alınmaktadır.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Kaan Öztürk (BT Sistem Sorumlusu) | Taslak | 16.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 20.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 23.11.2026 |
