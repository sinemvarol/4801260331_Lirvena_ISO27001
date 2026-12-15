# KAN-010 Oltalama Simülasyonu Sonuç Raporu (18.11.2026)

> **SENTETİK KANIT.** Kişi adları raporda yer almaz; sonuçlar birim bazında verilmiştir.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-010 |
| Kontroller | A.6.3, A.8.5 |
| Risk | RSK-009 |
| Hedef | HDF-02 (KPI-02) |
| Simülasyonu yürüten | Kaan Öztürk (BT Sistem Sorumlusu), içerik Deniz Karaca |
| Bilgi sınıfı | Gizli |

## Senaryo

"Müşteri hastane bilgi işlem birimi" görünümlü, "acil: HBYS lisans doğrulaması" başlıklı e-posta. Bağlantı, kurumsal giriş sayfasına benzeyen bir simülasyon sayfasına gider. Sayfaya girilen bilgiler kaydedilmez; yalnız giriş yapıldığı bilgisi tutulur. E-posta 18.11.2026 09:00'da 90 çalışana gönderildi.

> Not: Aynı gün 10:42'de benzer temalı **gerçek** bir oltalama girişimi bildirilmiştir (OLY-001). Bu iki olay birbirinden bağımsızdır.

## Sonuçlar (48 saat)

| Ölçüt | Sayı | Oran |
|---|---|---|
| Alıcı | 90 | |
| E-postayı açan | 71 | %79 |
| Bağlantıya tıklayan | 20 | **%22 (KPI-02 başlangıç değeri)** |
| Sahte sayfaya bilgi giren | 7 | %7,8 |
| Şüpheli e-posta olarak bildiren | 31 | %34 |

## Birim bazında tıklama oranı

| Birim | Alıcı | Tıklayan | Oran |
|---|---|---|---|
| Yazılım geliştirme | 34 | 5 | %15 |
| Entegrasyon | 6 | 1 | %17 |
| Kalite ve test | 8 | 1 | %13 |
| Müşteri destek | 18 | 6 | %33 |
| Barındırma ve operasyon | 6 | 0 | %0 |
| BT ve bilgi güvenliği | 4 | 0 | %0 |
| Satış ve proje yönetimi | 7 | 4 | %57 |
| İK, idari işler, finans, hukuk ve Genel Müdür | 7 | 3 | %43 |

## Değerlendirme ve eylemler

- **Birim farkı:** Müşteri destek ile satış birimleri müşteri yazışmalarına alışkın oldukları için hastane görünümlü e-postaya daha çok güvenmiştir.
- **Geri bildirim eğitimi:** Tıklayan 20 kişiye 15 dakikalık geri bildirim modülü atandı. 30.11.2026 itibarıyla 20/20 tamamlandı (EGT-004).
- **Bilgi girenler:** Sahte sayfaya bilgi giren 7 kişinin MFA kaydı kontrol edildi, 7/7'sinde MFA açık.
- **Sonraki simülasyon:** Şubat 2027'de yapılacak. Müşteri destek ve satış birimleri için ek kısa oturum planlandı.
