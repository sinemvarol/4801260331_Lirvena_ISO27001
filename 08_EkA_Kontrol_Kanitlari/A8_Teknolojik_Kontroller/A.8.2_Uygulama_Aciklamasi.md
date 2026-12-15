# A.8.2 Uygulama Açıklaması: Ayrıcalıklı Erişim Hakları

**Doküman kodu:** LRV-KUA-09  
**Sürüm:** 1.0  
**Sahip:** BT Sistem Sorumlusu (Kaan Öztürk)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 25.11.2026  
**Gözden geçirme tarihi:** DEG-001 tamamlandığında (Nisan 2027)  
**ISO 27001 ilişkisi:** Ek A A.8.2, 8.1

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.8.2 |
| Kuruluşa özgü ad | Ayrıcalıklı hesapların envanterle yönetilmesi, PAM üzerinden kullanılması ve üç ayda bir gözden geçirilmesi |
| Kontrol sahibi | BT Sistem Sorumlusu |
| SoA durumu | Uygulanabilir, Kısmen (PAM geçişi sürüyor) |
| Bağlı riskler | RSK-001 (Kritik, 20), RSK-007 (Yüksek, 12) |
| Bağlı işleme planları | RIP-001, RIP-007 |
| İlgili politika ve prosedürler | POL-002, PRC-002, PRC-006, WFL-001, WFL-002 |

## Seçim dayanağı

- **Risk:**
  - RSK-001, risk kaydındaki tek Kritik risktir. Ekipçe paylaşılan uzaktan destek hesabının ele geçirilmesi, 17 hastanenin sunucusuna erişim sağlayabilir.
  - RSK-007'de ayrılan çalışanların yönetici ve VPN hesaplarının geç kapatıldığı görülmüştür.
- **Sözleşme:** Müşteri gizlilik sözleşmeleri (GRK-04), hastane sistemlerine erişen kişinin kimliğinin bilinmesini gerektirir.
- **İş ihtiyacı:** Barındırma ortamındaki yönetici hesapları 9 bulut müşterisinin verisine doğrudan erişir.

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Kapsam | Dizin hizmeti yönetici hesapları, barındırma ve veri tabanı yönetici hesapları, kod deposu ve derleme hattı yönetici hesapları, uzaktan destek hesapları, servis hesapları, acil erişim hesabı. Kasım 2026'da toplam 47 hesap |
| Envanter | BT Sistem Sorumlusu ayrıcalıklı hesap envanterini tutar (KAN-003). Her hesabın türü, sistemi, sahibi, onaylayanı, MFA ve PAM durumu kayıtlıdır |
| Kişiye özel ve ayrı hesap | Yönetici yetkisi olan çalışanlar yönetici işleri için ayrı bir hesap kullanır. Ortak hesap açılmaz. Servis hesaplarında etkileşimli oturum kapalıdır |
| Teknik ayar | Etkileşimli ayrıcalıklı hesapların tamamında MFA zorunlu. Müşteri sunucularına ve üretim veri tabanlarına erişim PAM üzerinden, en çok 8 saatlik pencereyle ve oturum kaydıyla yapılır (pilot 3 müşteride 26.11.2026'dan itibaren) |
| Süreç | Ayrıcalıklı hesap talebi varlık sahibinin onayıyla açılır. Ayrılışta WFL-002 ile son iş günü kapatılır. Görev değişikliğinde 5 iş günü içinde kaldırılır |
| Sıklık | Üç ayda bir tam gözden geçirme (varlık sahipleri). Haftalık PAM oturum örneklemi (Müşteri Destek Müdürü) |
| Üretilen kayıtlar | Ayrıcalıklı hesap envanteri, üç aylık gözden geçirme tutanağı (KAN-002), PAM onay ve oturum kayıtları, ayrılış kapatma kayıtları (KAN-023) |
| Ölçüm | KPI-03 Ayrıcalıklı hesap gözden geçirme oranı (hedef %100), HDF-01 PAM oturum oranı |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-002 Q4-2026 erişim hakları gözden geçirme tutanağı | KAN-002_Erisim_Gozden_Gecirme_Tutanagi.md |
| KAN-003 Ayrıcalıklı hesap envanteri ve PAM yapılandırma özeti | KAN-003_Ayricalikli_Hesap_Envanteri_ve_PAM_Ozeti.md |
| KAN-023 Kasım 2026 ayrılış kontrol listesi örneklemi | ../A6_Insan_Kontrolleri/KAN-023_Ayrilis_Kontrol_Listesi_Orneklemi.csv |

Tüm kanıtlar **sentetiktir**; hesap adları kod numaralarıyla anonimleştirilmiştir.

## Etkinlik testi

- **Test formu:** A.8.2_Test_Formu.md (25.11.2026, Bilgi Güvenliği Uzmanı)
- **Sonuç:** **Kısmen etkili**
- **Uygun bulunanlar:**
  - envanter ile dizin uyumu
  - MFA kapsamı
  - pilot müşterilerdeki PAM oturumları
- **Uygun bulunmayanlar:**
  - iki servis hesabının sahipsiz olması
  - Kasım ayında ayrılan bir destek uzmanının VPN hesabının 9 gün geç kapatılması

## Takip

- **Sahipsiz servis hesapları:** Anlık düzeltme olarak 26.11.2026'da devre dışı bırakıldı. Servis hesabı talep formuna "sahip" alanı zorunlu olarak eklenecek (iyileştirme önerisi).
- **Ayrılış hesabının geç kapatılması:** Uygunsuzluk olarak kaydedildi, kök neden analizi ve düzeltici faaliyet DUF-001 ile yürütülecek (07_Iyilestirme).
- **Yeniden test:** DUF-001 tamamlandıktan sonra (Mart 2027) ve PAM geçişi bittiğinde (Nisan 2027) yapılacak.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Kaan Öztürk (BT Sistem Sorumlusu) | Taslak | 20.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 24.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 25.11.2026 |
