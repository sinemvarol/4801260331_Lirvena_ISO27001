# KAN-017 SAST/SCA Tarama Özeti, Korumalı Dal Kuralı ve Birleştirme Örneklemi

> **SENTETİK KANIT.** Depo, kişi ve dosya adları anonimleştirilmiştir. Kaynak kod parçası içermez.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-017 |
| Kontroller | A.8.28, A.8.4, A.5.21, A.5.32, A.5.3 |
| Riskler | RSK-014, RSK-003 |
| Dönem | 15–25.11.2026 |
| Sahip | Burak Ertürk (Ürün Geliştirme Müdürü) |
| Bilgi sınıfı | Gizli |

## 1. Korumalı dal ayarları (ana dal, 26.11.2026 ekran dökümünün metin özeti)

| Ayar | Değer |
|---|---|
| Doğrudan gönderim | Kapalı (yalnız birleştirme isteğiyle) |
| Gerekli onay sayısı | 2 |
| Yazarın kendi onayı | Sayılmaz |
| Yeni değişiklik gönderildiğinde eski onaylar | Geçersiz olur |
| Zorunlu durum kontrolleri | Derleme, birim testleri, SAST, SCA |
| Yöneticiler için istisna | Yok |
| Tek onaylı birleştirme denemesi (test, 26.11.2026 14:05, yönetici hesabı) | Reddedildi: "2 onay gerekli, 1 mevcut" |

## 2. Tarama özeti (15–25.11.2026)

| Tarama | Çalışma sayısı | Derlemeyi durduran bulgu | Açık kalan kritik/yüksek |
|---|---|---|---|
| SAST | 38 | 1 yüksek (SQL birleştirme, raporlama modülü, 19.11.2026) | 0 |
| SCA (açık kaynak bağımlılık ve lisans) | 38 | 0 | 0 (2 orta bulgu, kütüphane güncellemesi Aralık sürümüne planlandı) |

## 3. Birleştirme örneklemi (38 birleştirmeden rastgele 10)

| Birleştirme | Tarih | Modül | Yazar | Onaylayan 1 | Onaylayan 2 | SAST | SCA | Yetki/kiracı maddesi | Uygun |
|---|---|---|---|---|---|---|---|---|---|
| BRL-4411 | 16.11.2026 | Poliklinik | GLS-07 | GLS-12 | GLS-03 | Geçti | Geçti | İşaretli | Evet |
| BRL-4415 | 16.11.2026 | Faturalama | GLS-21 | GLS-02 | GLS-18 | Geçti | Geçti | İşaretli | Evet |
| BRL-4422 | 17.11.2026 | Arayüz metinleri | GLS-30 | GLS-11 | GLS-07 | Geçti | Geçti | Uygulanmaz (gerekçeli) | Evet |
| BRL-4430 | 18.11.2026 | Laboratuvar entegrasyonu | GLS-14 | GLS-05 | GLS-21 | Geçti | Geçti | İşaretli | Evet |
| BRL-4437 | 19.11.2026 | Hasta kabul | GLS-09 | GLS-12 | GLS-26 | Geçti | Geçti | İşaretli | Evet |
| BRL-4441 | 20.11.2026 | Raporlama (19.11 bulgusunun düzeltmesi) | GLS-16 | GLS-02 | GLS-05 | Geçti | Geçti | İşaretli | Evet |
| BRL-4446 | 23.11.2026 | Arayüz metinleri | GLS-33 | GLS-18 | GLS-11 | Geçti | Geçti | Uygulanmaz (gerekçeli) | Evet |
| BRL-4452 | 24.11.2026 | e-Nabız gönderim | GLS-24 | GLS-14 | GLS-02 | Geçti | Geçti | İşaretli | Evet |
| BRL-4455 | 24.11.2026 | Yatan hasta | GLS-04 | GLS-09 | GLS-30 | Geçti | Geçti | İşaretli | Evet |
| BRL-4459 | 25.11.2026 | Yardım sayfası | GLS-28 | GLS-07 | GLS-16 | Geçti | Geçti | Uygulanmaz (gerekçeli) | Evet |

**Doğrulayan:** Selin Aydın, 26.11.2026
