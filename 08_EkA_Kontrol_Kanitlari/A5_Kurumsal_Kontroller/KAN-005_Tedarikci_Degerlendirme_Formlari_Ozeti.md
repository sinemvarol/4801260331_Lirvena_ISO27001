# KAN-005 Kritik Tedarikçi Güvenlik Değerlendirme Formları Özeti

> **SENTETİK KANIT.** Tedarikçi adları anonimleştirilmiştir. Puanlar 10 soruluk forma göre (her soru 0, 5 veya 10 puan) verilmiştir.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-005 |
| Kontroller | A.5.19, A.5.20, A.5.23, A.8.21 |
| Riskler | RSK-013, RSK-008 |
| Kayıt | REG-010 (05_Isletim/06_Tedarikci_Degerlendirme.csv) |
| Bilgi sınıfı | Gizli |

## Puan tablosu

| Soru | TED-001 Birincil DC | TED-002 FKM DC | TED-003 E-posta SaaS | TED-004 SMS sağlayıcısı |
|---|---|---|---|---|
| S1 Bağımsız güvenlik belgesi veya raporu | 10 (ISO 27001 belgesi) | 5 (belge başvuru aşamasında) | 10 (bağımsız denetim raporu) | 0 (yok) |
| S2 Erişim kontrolü | 10 | 10 | 10 | 5 (yönetim paneli MFA isteğe bağlı) |
| S3 Olay bildirim süresi | 10 (24 saat) | 5 (48 saat) | 5 (72 saat) | 0 (tanımsız) |
| S4 Alt tedarikçi yönetimi | 5 | 5 | 10 (yayımlı liste) | 5 |
| S5 Veri yerleşimi | 10 (Türkiye) | 10 (Türkiye) | 10 (Türkiye) | 10 (Türkiye) |
| S6 Yedekleme ve süreklilik | 10 | 10 | 10 | 5 (tek gönderim altyapısı) |
| S7 Fiziksel güvenlik | 10 | 10 | 10 | 10 |
| S8 Personel gizlilik taahhüdü | 5 | 10 | 10 | 10 |
| S9 Sözleşme sonu veri iadesi ve imhası | 3 (yalnız donanım iadesi tanımlı) | 4 (yalnız donanım iadesi tanımlı) | 5 (sözleşmede yok, sağlayıcının yayımlı silme politikasına atıf var) | 6 (sözlü taahhüt, yazılı değil) |
| S10 Denetim hakkı | 5 (yıllık ziyaret) | 5 (sözleşmede yok, ziyaret kabul ediliyor) | 5 (denetim hakkı yerine yıllık bağımsız rapor) | 10 (denetime açık) |
| **Toplam** | **78** | **74** | **85** | **61** |
| Karar | Kabul | Kabul | Kabul | Eylem planıyla kabul |
| Değerlendiren | Ece Tunalı, 12.11.2026 | Ece Tunalı, 20.11.2026 | Kaan Öztürk, 18.11.2026 | Zeynep Koral, 25.11.2026 |
| Gözden geçiren | Deniz Karaca | Deniz Karaca | Deniz Karaca | Deniz Karaca |

> **Puanlama notu:** S9'da ara değerler (3, 4, 6) kullanılmıştır. Form sürüm 1.0'da cevaplar 0, 5 veya 10 olarak tasarlanmıştı. S9 için "kısmi karşılama" derecelendirmesine ihtiyaç duyulduğundan form sürüm 1.1'de S9'a 0–10 arası serbest puanlama eklenmiştir (25.11.2026, BGYS Yöneticisi onayı). TED-001 ve TED-002'nin S9 puanları aynı gün yeni ölçeğe göre yeniden verilmiştir. Diğer sorular 0/5/10 olarak kalmıştır.

## TED-004 eylem planı (REG-010 ile aynı)

1. Veri işleme sözleşmesi imzalanacak (alt işleyen yükümlülükleri, 24 saat bildirim, iade ve imha). Son tarih 31.12.2026.
2. SMS içeriğinde hasta adı yerine baş harfler kullanılacak (ürün sürümü Ocak 2027).
3. Müşteri hastanelerden alt işleyen onayı alınacak (veri işleme sözleşmesi ekiyle).
4. Yeniden değerlendirme: 25.02.2027.
