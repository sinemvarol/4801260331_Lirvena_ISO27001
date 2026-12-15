# Güvenli Yazılım Geliştirme ve Değişiklik Yönetimi Prosedürü

**Doküman kodu:** LRV-PRC-001  
**Yönetim sistemi:** Entegre (BGYS ve KYS)  
**Sürüm:** 1.0  
**Süreç sahibi:** Ürün Geliştirme Müdürü  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 15.11.2026  
**Gözden geçirme tarihi:** 15.11.2027  
**Üst politika:** POL-001  
**İlgili standart maddeleri:** A.5.3, A.5.8, A.5.21, A.8.4, A.8.19, A.8.25, A.8.26, A.8.27, A.8.28, A.8.29, A.8.31, A.8.32, A.8.33

## Amaç ve kapsam

Lirvena HBYS'ye ve barındırma ortamına yapılan her değişikliğin güvenlik gereksinimleri tanımlanarak, incelenerek, test edilerek ve onaylanarak üretime alınmasını sağlar.

- **Kapsam:** Fikirden başlayıp imzalı sürüm paketinin müşterilere dağıtımına kadar uzanan süreç. Bakanlık sürüm notlarına uyum değişiklikleri ile barındırma ortamındaki yapılandırma değişiklikleri de kapsamdadır.
- **Kapsam dışı:** Müşteri hastanelerin kendi altyapı değişiklikleri.
- **Bağlı riskler:**
  - RSK-003: derleme hattına zararlı kod
  - RSK-006: Bakanlık sürüm uyumu
  - RSK-014: güvenli olmayan kod

## Tanımlar ve girdiler

| Terim veya girdi | Açıklama | Kaynak |
|---|---|---|
| Değişiklik talebi | Yeni özellik, hata düzeltmesi, Bakanlık uyumu veya altyapı değişikliği talebi | Talep sistemi |
| Kritik değişiklik | Kimlik doğrulama, yetkilendirme, kiracı ayrımı, faturalama veya Bakanlık entegrasyonu kodunu etkileyen değişiklik | Bu prosedür |
| Bakanlık uyum kapısı | Sürüm notu ve veri tanımı değişikliklerinin kontrol edildiği onay adımı | RIP-006 |
| SAST / SCA | Kaynak kodda statik güvenlik analizi / açık kaynak bağımlılık taraması | Derleme hattı |
| Değişiklik Danışma Toplantısı (DDT) | Haftalık sürüm onay toplantısı | Bu prosedür |

## Roller

| Rol | Sorumluluk | RACI değeri |
|---|---|---|
| Ürün Geliştirme Müdürü | Sürecin sahibi, DDT başkanı | A |
| Geliştirici | Kodlama, birim testi, güvenlik gereksinimlerinin uygulanması | R |
| Kod inceleyiciler (en az 2) | Güvenlik kontrol listesine göre inceleme | R |
| Kalite ve Test Lideri | Fonksiyonel ve güvenlik testleri, maskeli test verisi | R |
| Entegrasyon Ekip Lideri | Bakanlık uyum kapısı | R |
| Barındırma ve Operasyon Müdürü | Bulut ortamına dağıtım ve geri dönüş | R |
| BGYS Yöneticisi | Kritik değişikliklerde danışılır | C |

## Prosedür adımları

| No | Sorumlu | Girdi veya tetikleyici | Yapılacak işlem | Kontrol veya karar ölçütü | Çıktı | Kanıt veya kayıt |
|---|---|---|---|---|---|---|
| 1 | Ürün yöneticisi | Değişiklik talebi | Talebi kaydet, kritik değişiklik olup olmadığını işaretle | Kritikse adım 2 zorunlu | Onaylı talep | Talep kaydı |
| 2 | Geliştirici ve BGYS Yöneticisi | Kritik değişiklik | Güvenlik gereksinimlerini ve basit tehdit modelini yaz (kim kötüye kullanabilir, hangi veri etkilenir) | Gereksinim kontrol listesi tamam | Güvenlik gereksinimleri | Talep ekinde kontrol listesi |
| 3 | Geliştirici | Gereksinimler | Güvenli kodlama standardına göre kodla; her veri erişiminde nesne düzeyinde yetki ve kiracı kontrolü yap | Standart ihlali yok | Kod değişikliği | Kod deposu |
| 4 | İki inceleyici | Birleştirme isteği | Güvenlik kontrol listesiyle incele; geliştirici kendi kodunu onaylayamaz | 2 onay olmadan ana dala birleştirme teknik olarak engelli | Onaylı birleştirme | Depo onay kaydı (KAN-017) |
| 5 | Derleme hattı (otomatik) | Birleştirme | SAST ve SCA taramaları | Kritik veya yüksek bulgu varsa derleme durur | Tarama raporu | KAN-017 |
| 6 | Kalite ve Test Lideri | Derlenmiş paket | Fonksiyonel test ve yetkilendirme test senaryoları; yalnız maskeli veri (A.8.33) | Kritik hata 0 | Test raporu | Test aracı kaydı |
| 7 | Entegrasyon Ekip Lideri | Bakanlık sürüm notu içeren değişiklik | Bakanlık uyum kapısı: veri tanımı karşılaştırması ve Bakanlık test servisine regresyon testi | Uyum kontrol listesi tamam | Uyum onayı | KAN-020 |
| 8 | DDT | Sürüm adayı | Risk, test sonuçları ve geri dönüş planını değerlendir | Açık kritik bulgu yok, geri dönüş planı var | Sürüm onayı | DDT tutanağı |
| 9 | Derleme hattı | Onaylı sürüm | Paketi imzala (Şubat 2027'ye kadar derleme sunucusundaki anahtarla, sonrasında anahtar kasasıyla) | İmza doğrulaması başarılı | İmzalı paket | Sürüm kaydı |
| 10 | Barındırma ve Operasyon Müdürü / Destek | İmzalı paket | Bulut ortamına bakım penceresinde dağıt; yerinde kurulumlu müşterilere güncelleme duyurusu yap | Dağıtım sonrası sağlık kontrolü başarılı | Canlı sürüm | Değişiklik kaydı |

## İstisna ve eskalasyon

- **Acil değişiklik:** Üretimdeki kritik bir hata veya istismar edilen bir açık için yapılır.
  - DDT toplantısı beklenmeden Ürün Geliştirme Müdürü ve Barındırma ve Operasyon Müdürü onayıyla üretime alınabilir.
  - İki onaylı inceleme ve otomatik taramalar atlanamaz.
  - Değişiklik sonraki DDT'de geriye dönük gözden geçirilir.
- **Görev ayrılığı:** Kodu yazan kişi aynı değişikliği onaylayamaz ve üretime alamaz. Küçük ekiplerde bu kural için istisna verilmez; gerekirse başka ekipten inceleyici atanır.
- **Taramada kritik bulgu:** Bulgu düzeltilmeden sürüm çıkmaz. Yanlış pozitif olduğu düşünülen bulgu BGYS Yöneticisinin onayıyla gerekçeli olarak kapatılır.

## Performans ölçütleri

| Ölçüt | Hesaplama veya değerlendirme yöntemi | Hedef | Sıklık | Sorumlu |
|---|---|---|---|---|
| Korumasız birleştirme | Ana dala 2 onaysız birleştirme sayısı | 0 | Aylık | Ürün Geliştirme Müdürü |
| Açık kritik bulgu ile çıkan sürüm | Sürüm anında açık kritik/yüksek SAST veya DAST bulgusu olan sürüm sayısı | 0 | Her sürüm | Kalite ve Test Lideri |
| Bakanlık uyumu | Yürürlük tarihinden önce üretime alınan sürüm notu oranı | %100 | Her duyuru | Entegrasyon Ekip Lideri |

## İlgili dokümanlar ve kayıt saklama

| Doküman veya kayıt | Kod | Saklama süresi | Saklama yeri | Erişim yetkisi |
|---|---|---|---|---|
| Güvenli kodlama standardı | PRC-001 eki | Ürün ömrü | Kurum içi wiki | Geliştirme ve test |
| Birleştirme ve onay kayıtları | KAN-017 | Ürün ömrü | Kod deposu | Geliştirme |
| SAST ve SCA raporları | KAN-017 | 2 yıl | Derleme hattı | Geliştirme, BGYS |
| Bakanlık uyum kontrol listeleri | KAN-020 | 5 yıl | Talep sistemi | Entegrasyon, BGYS |
| DDT tutanakları | | 5 yıl | Belge yönetim sistemi | Yöneticiler |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik özeti | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 0.1 | 05.11.2026 | İlk taslak | Burak Ertürk | |
| 1.0 | 15.11.2026 | İki onaylı inceleme, SAST/SCA ve Bakanlık uyum kapısı (RIP-003, RIP-006, RIP-014) eklendi | Burak Ertürk | Selim Akdağ |
