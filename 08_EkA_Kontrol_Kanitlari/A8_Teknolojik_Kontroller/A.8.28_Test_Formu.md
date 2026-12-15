# Kontrol Uygulama ve Etkinlik Testi: A.8.28

**Doküman kodu:** LRV-KTF-12  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 26.11.2026  
**Gözden geçirme tarihi:** 26.11.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Güvenli kodlama kontrolünün, incelenmemiş veya güvenlik açığı içeren kodun ana dala ve sürüme girmesini önlemede etkili olup olmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.8.28
- **Kuruluşa özgü kontrol adı:** Güvenli kodlama standardı, iki onaylı kod incelemesi ve zorunlu SAST/SCA
- **Kontrol sahibi:** Ürün Geliştirme Müdürü (Burak Ertürk)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-014, RSK-003
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **Kod incelemesi:** Korumalı dal ayarı iki onayı zorunlu kılar ve yazarın kendi kodunu onaylamasını engeller.
- **Otomatik tarama:** Derleme hattında SAST ve SCA her birleştirmede çalışır, kritik veya yüksek bulgu derlemeyi durdurur.
- **Kontrol listesi:** İnceleyiciler güvenlik kontrol listesini işaretler.

## Test amacı ve yöntemi

- **Amaç:** Tasarım uygunluğu ve 15–25.11.2026 dönemindeki işletim etkinliği.
- **Yöntem:**
  - **Yapılandırma kontrolü:** Korumalı dal ayarları.
  - **Yeniden uygulama:** Yöneticinin tek onayla birleştirme denemesi.
  - **Örneklem incelemesi:** Birleştirme kayıtları ve tarama raporları.
- **Örneklem:**
  - Dönemdeki 38 birleştirmeden rastgele 10
  - Dönemde derlemeyi durduran tüm tarama bulguları (1)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Ana dalda korumalı dal ayarı açık: 2 onay zorunlu, yazar onayı sayılmaz, yöneticiler dahil zorlanır | KAN-017 | Uygun |
| 2 | Yönetici hesabıyla tek onaylı birleştirme denemesi reddedilir | KAN-017 | Uygun. Deneme reddedildi (test dalında, 26.11.2026) |
| 3 | Örneklemdeki 10 birleştirmenin hepsinde yazardan farklı 2 onay var | KAN-017 | Uygun. 10/10 |
| 4 | Örneklemdeki 10 birleştirmenin hepsinde SAST ve SCA çalışmış ve geçmiş | KAN-017 | Uygun. 10/10 |
| 5 | İnceleyiciler güvenlik kontrol listesini işaretlemiş, özellikle "nesne düzeyinde yetki ve kiracı kontrolü" maddesi | KAN-017 | Uygun. 10/10. 3 birleştirmede bu madde "uygulanmaz" olarak gerekçeli işaretlenmiş (yalnız arayüz metni değişikliği) |
| 6 | Derlemeyi durduran bulgu düzeltilmeden sürüme girmemiş | KAN-017 | Uygun. 1 yüksek SAST bulgusu (birleştirilmiş SQL sorgusu, raporlama modülü) 19.11.2026'da derlemeyi durdurdu. Parametreli sorguyla düzeltilip 20.11.2026'da birleştirildi. 26.11.2026 tarihli sürüm adayında açık bulgu yok |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:**
- **Zorunlu teknik engeller:** Kod incelemesi ve taramalar teknik olarak zorunlu, yöneticiler dahil atlanamıyor.
- **Örneklem:** Örneklemin tamamında kurallar uygulanmış.
- **Önleme:** Gerçek bir yüksek bulgu sürüme girmeden durdurulmuş.
- **Kapsam sınırı:** Kontrol, çalışma anında ortaya çıkan yetkilendirme hatalarını (DAST, kiracı ayrımı testi) kapsamaz. Bu boşluk A.8.29'da ve RSK-014'ün süreli kabulünde ele alınmıştır.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 26.11.2026 |
| Gözden geçiren | Burak Ertürk (Ürün Geliştirme Müdürü, kontrol sahibi) | Uygun | 26.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 26.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 26.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
