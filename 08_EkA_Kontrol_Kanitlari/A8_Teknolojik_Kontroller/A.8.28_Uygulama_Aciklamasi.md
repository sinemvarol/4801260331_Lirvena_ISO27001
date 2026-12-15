# A.8.28 Uygulama Açıklaması: Güvenli Kodlama

**Doküman kodu:** LRV-KUA-12  
**Sürüm:** 1.0  
**Sahip:** Ürün Geliştirme Müdürü (Burak Ertürk)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 26.11.2026  
**Gözden geçirme tarihi:** 26.11.2027  
**ISO 27001 ilişkisi:** Ek A A.8.28 (A.8.4, A.8.25, A.5.21 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.8.28 |
| Kuruluşa özgü ad | Güvenli kodlama standardı, iki onaylı kod incelemesi ve derleme hattında zorunlu SAST/SCA |
| Kontrol sahibi | Ürün Geliştirme Müdürü |
| SoA durumu | Uygulanabilir, Uygulandı |
| Bağlı riskler | RSK-014 (çok kiracılı yetkilendirme hatası), RSK-003 (derleme hattına zararlı kod) |
| Bağlı işleme planları | RIP-003, RIP-014 |
| İlgili prosedür | PRC-001 |

## Seçim dayanağı

- **Risk:**
  - 2025 sızma testinde bir yetkilendirme bulgusu çıktı.
  - Çok kiracılı bulut mimarisinde bu tür bir hata başka müşterinin hasta verisine erişim demektir (RSK-014).
  - İncelenmeden birleştirilen kod derleme hattı üzerinden tüm müşterilere ulaşabilir (RSK-003).
- **Yasal:** Hasta verisinin gizliliği (GRK-06). Bakanlık uyumlu yazılım beklentisi (GRK-07).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Standart | Güvenli kodlama standardı (PRC-001 eki). Şunları kapsar: her veri erişiminde nesne düzeyinde yetki ve kiracı kimliği kontrolü, parametreli sorgular, çıktı kodlama, gizli bilgilerin koda yazılmaması, onaylı kütüphane listesi |
| Kod incelemesi | Ana dala her birleştirme en az iki inceleyicinin onayını gerektirir. Kodun yazarı onay veremez. Kural kod deposunda korumalı dal ayarıyla zorunludur; yöneticiler de atlayamaz. İnceleyiciler güvenlik kontrol listesini işaretler |
| Otomatik tarama | Derleme hattında SAST ve açık kaynak bağımlılık taraması (SCA) her birleştirmede çalışır. Kritik veya yüksek bulguda derleme durur |
| Eğitim | Geliştirme ve test ekiplerine güvenli kodlama eğitimi (EGT-003, 24.11.2026) |
| Sıklık | Her birleştirme (Kasım 2026'da ortalama günde 4) |
| Üretilen kayıtlar | Birleştirme onay kayıtları, tarama raporları (KAN-017) |
| Ölçüm | Korumasız birleştirme sayısı (hedef 0), açık kritik/yüksek bulguyla çıkan sürüm (hedef 0) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-017 SAST/SCA tarama özeti, korumalı dal kuralı ve birleştirme örneklemi | KAN-017_SAST_ve_Kod_Inceleme_Orneklemi.md |

Kanıt **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.8.28_Test_Formu.md (26.11.2026)
- **Sonuç:** **Etkili**

## Takip

- Sürüm öncesi DAST ve kiracı ayrımı testleri A.8.29 kapsamında 2027 Q1'de devreye alınacak (RIP-014).
- RSK-014'ün Genel Müdür süreli kabulü 30.04.2027'de yeniden değerlendirilecek.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Burak Ertürk (Ürün Geliştirme Müdürü) | Taslak | 19.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 25.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 26.11.2026 |
