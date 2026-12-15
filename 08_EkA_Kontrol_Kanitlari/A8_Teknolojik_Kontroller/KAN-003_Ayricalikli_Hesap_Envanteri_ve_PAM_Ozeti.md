# KAN-003 Ayrıcalıklı Hesap Envanteri ve PAM Yapılandırma Özeti

> **SENTETİK KANIT.** Hesap adları kod numaralarıyla anonimleştirilmiştir. Gerçek sistem adı, IP adresi veya parola içermez.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-003 |
| Kontroller | A.8.2, A.5.16, A.8.18 |
| Riskler | RSK-001, RSK-007 |
| Tarih | 25.11.2026 (envanter dökümü), 30.11.2026 (PAM pilot özeti) |
| Sahip | Kaan Öztürk (BT Sistem Sorumlusu) |
| Bilgi sınıfı | Gizli |

## 1. Ayrıcalıklı hesap envanteri özeti (25.11.2026)

| Hesap türü | Adet | Etkileşimli oturum | MFA | PAM üzerinden | Sahibi kayıtlı |
|---|---|---|---|---|---|
| Dizin yönetici hesapları (ADM-01..ADM-06) | 6 | Evet | 6/6 | Hayır (doğrudan yönetim ağından) | 6/6 |
| Barındırma ve veri tabanı yönetici hesapları (ADM-07..ADM-18) | 12 | Evet | 12/12 | 4/12 (geçiş planı Ocak 2027) | 12/12 |
| Kod deposu ve derleme hattı yöneticileri (ADM-19..ADM-25) | 7 | Evet | 7/7 | Hayır | 7/7 |
| Uzaktan destek hesapları, kişiye özel (DST-01..DST-11) | 11 | Evet | 11/11 | 11/11 (pilot müşterilerde) | 11/11 |
| Diğer etkileşimli ayrıcalıklı hesaplar (ADM-26..ADM-28) | 3 | Evet | 3/3 | Hayır | 3/3 |
| Servis hesapları (SVC-01..SVC-06, SVC-11, SVC-12) | 8 | Hayır | Uygulanmaz | Uygulanmaz | 6/8 (SVC-11, SVC-12 sahipsiz) |
| **Toplam** | **47** | 39 | **39/39** | | **45/47** |

Not: Acil erişim hesabı (ADM-28), "diğer etkileşimli ayrıcalıklı hesaplar" içindedir. Parolası mühürlü zarfta, kasada saklanır; kullanım kaydı yoktur.

## 2. PAM yapılandırma özeti

| Ayar | Değer |
|---|---|
| Kimlik doğrulama | Kişiye özel hesap + MFA (uygulama tabanlı) |
| Erişim penceresi | Talep başına en çok 8 saat, pencere bitiminde oturum otomatik kapanır |
| Onay | Müşteri onaylayıcısı (PAM e-posta onayı) veya önceden onaylı 2 saatlik acil pencere |
| Oturum kaydı | Tüm oturumlar video ve komut kaydıyla, şifreli, 1 yıl saklama |
| Yardımcı programlar | Veri tabanı yönetim araçları yalnız PAM oturumu içinde açılabilir (A.8.18) |
| Yedeklilik | İki PAM sunucusu (etkin/pasif) |

## 3. Pilot müşterilerde oturum özeti (26–30.11.2026)

| Müşteri kodu | Oturum sayısı | Müşteri onaylı | Acil pencere | PAM kaydı var |
|---|---|---|---|---|
| M03 | 4 | 4 | 0 | 4 |
| M08 | 5 | 4 | 1 (aynı gün bilgilendirildi) | 5 |
| M14 | 2 | 2 | 0 | 2 |
| **Toplam** | **11** | **10** | **1** | **11/11** |

## 4. VPN kayıt sorgusu özeti (A.8.2 testi adım 6)

- **Sorgu:** AYR-2611-01 hesabı, 06.11.2026 18:00 – 15.11.2026 11:30 arası VPN giriş ve giriş denemesi
- **Sonuç:** 0 kayıt
- **Sorguyu yapan:** Selin Aydın, 25.11.2026
