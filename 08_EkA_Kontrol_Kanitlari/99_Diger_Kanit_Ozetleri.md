# Diğer Kanıt Özetleri

Bu dosya, ayrıntılı test kapsamındaki 12 kontrol dışında kalan kontrollerin kanıtlarını özet olarak toplar. Her başlık kanıt indeksindeki (01_Kanit_Indeksi.csv) bir satıra karşılık gelir.

> **SENTETİK KANITLAR.** Tüm değerler ders projesi için üretilmiştir. Sistem adı, IP adresi, parola, gerçek kişi veya kurum bilgisi içermez.

---

## KAN-004

**MFA yapılandırma özeti** (A.8.5, A.5.17 | RSK-001, RSK-009 | Kaan Öztürk | 30.11.2026)

| Sistem | MFA zorunlu | Yöntem | Kapsam (30.11.2026) |
|---|---|---|---|
| VPN | Evet | Uygulama tabanlı, numara eşleştirmeli bildirim | 90/90 kullanıcı |
| Kurumsal e-posta ve işbirliği | Evet | Aynı | 90/90 |
| Kod deposu | Evet | Aynı | 46/46 hesap |
| PAM | Evet | Aynı | 20/20 |
| Barındırma yönetim panelleri | Evet | Aynı ve donanım anahtarı (yöneticiler) | 12/12 |

- **Yöntem:** SMS ile MFA kapalıdır. Numara eşleştirme, MFA bildirim yorgunluğu saldırılarına karşı açılmıştır.
- **Geçiş takvimi:** Yöneticiler Eylül 2026'dan beri; diğer kullanıcılar 02–30.11.2026 arasında kademeli geçti (OLY-001'deki kullanıcı 16.11.2026'da geçmişti).

---

## KAN-018

**Kod imzalama anahtarının anahtar kasasına taşınması, değişiklik kaydı** (A.8.24 | RSK-003 | Burak Ertürk | 18.11.2026)

| Alan | Değer |
|---|---|
| Değişiklik talebi | DT-2611-07, DDT onayı 18.11.2026 |
| Mevcut durum | İmzalama anahtarı derleme sunucusunda parola korumalı dosya olarak; erişim 3 kişiye indirildi (15.11.2026) |
| Hedef durum | Anahtar, dışarı aktarılamaz biçimde anahtar kasası hizmetinde; imzalama yalnız derleme hattının servis kimliğiyle; her imzalama işlemi kayıt altında |
| Takvim | Anahtar kasası kurulumu Ocak 2027, yeni anahtar üretimi ve müşterilere yeni sertifika dağıtımı Şubat 2027, eski anahtarın iptali 28.02.2027 |
| Durum | Kısmi (onaylı, uygulama Şubat 2027) |

---

## KAN-019

**EDR kapsama raporu** (A.8.7 | RSK-004 | Kaan Öztürk | 30.11.2026)

| Cihaz türü | Toplam | EDR kurulu | Kapsam |
|---|---|---|---|
| Dizüstü bilgisayarlar | 90 | 90 | %100 |
| Üretim sunucuları | 42 | 37 | %88 (Eylül: %70) |
| Test ve demo sunucuları | 16 | 14 | %88 |

- **Kalan sunucular:** 7 sunucu ek lisansla Ocak 2027'de kapsanacak (RIP-004).
- **Kasım tespitleri:** Engellenen zararlı yazılım tespiti 3 (tümü e-posta ekinden, uç noktalarda). Olay seviyesi Düşük.

---

## KAN-020

**Bakanlık sürüm uyum kontrol listesi** (A.8.32, A.8.29 | RSK-006 | Gizem Arslan | Kasım 2026)

| Duyuru | Bakanlık yayın tarihi | Yürürlük tarihi | Etkilenen modül | Uyum kapısı onayı | Üretim/dağıtım tarihi | Yürürlükten önce mi |
|---|---|---|---|---|---|---|
| SND-2611-A (veri tanımı alanı eklendi) | 04.11.2026 | 01.12.2026 | e-Nabız gönderim | 19.11.2026 | 26.11.2026 | Evet |
| SND-2611-B (servis sürümü güncellemesi) | 12.11.2026 | 15.12.2026 | MEDULA provizyon | 25.11.2026 | 03.12.2026 | Evet |

- **Takip:** Haftalık duyuru takibi 02.11.2026'dan beri yapılıyor (4 kayıt).
- **Regresyon testi:** Her iki değişiklikte Bakanlık test servisine karşı regresyon testi yapıldı ve başarılı oldu.
- **Reddedilen gönderim oranı:** Kasım 2026'da %0,2 (hedef %0,5'in altında).

---

## KAN-021

**Disk şifreleme ve MDM uyum raporu** (A.8.1, A.7.9 | RSK-010 | Kaan Öztürk | 28.11.2026)

| Ölçüt | Değer |
|---|---|
| Dizüstü sayısı | 90 |
| Tam disk şifreleme açık | 90 (%100, Eylül: %60) |
| MDM'ye kayıtlı | 90 (%100) |
| Uzaktan kilitleme/silme testi | 1 test cihazında 28.11.2026'da başarılı |
| Ekran kilidi 5 dakika | 90/90 |

---

## KAN-022

**USB depolama engeli yapılandırma özeti** (A.7.10, A.8.12 | RSK-017 | Kaan Öztürk | 30.11.2026)

| Ölçüt | Değer |
|---|---|
| Politika | USB yığın depolama, harici disk ve kart okuyucu yazma/okuma engelli; klavye, fare ve kulaklık serbest |
| Uygulandığı cihaz | 90/90 (yürürlük 16.11.2026) |
| Onaylı istisna | 0 |
| Kasım 2026'da engellenen takma denemesi | 6 (4'ü saha destek, kullanıcılara şifreli aktarım kanalı hatırlatıldı) |

---

## KAN-024

**FKM tatbikat raporu (Mayıs 2025) ve 2027 tatbikat planı** (A.5.30, A.8.14 | RSK-015, RSK-008 | Ece Tunalı)

| Alan | 18.05.2025 tatbikatı | 14.03.2027 planı |
|---|---|---|
| Kapsam | 3 bulut müşterisi veri tabanının FKM'de açılması | 9 bulut müşterisinin tamamı |
| Başarı ölçütü | 8 saat veya altı | 8 saat veya altı, RPO 1 saat veya altı |
| Sonuç | 6 saat 40 dakika, başarılı. Bir müşteride uygulama sunucusu yapılandırması elle düzeltildi | Planlı |
| Düzeltme | Uygulama sunucusu yapılandırmaları şablona alındı (2025) | |

---

## KAN-025

**Kritik işlemler için işletim kılavuzları listesi** (A.5.37 | RSK-011 | Burak Ertürk | 30.11.2026)

| Kritik işlem | Kılavuz | Yetkin kişi sayısı |
|---|---|---|
| Bulut veri tabanı geri yükleme | Var (PRC-003 eki) | 3 |
| FKM'ye geçiş | Var (PLN-001 eki) | 3 |
| Sürüm paketleme ve imzalama | Var | 2 |
| Bulut ortamına sürüm dağıtımı | Var | 3 |
| MEDULA servis yapılandırması | Var | 2 |
| e-Nabız gönderim kuyruğu yönetimi | Var | 2 |
| Faturalama modülü hata ayıklama | Yok (Şubat 2027) | 1 |
| Provizyon modülü hata ayıklama | Yok (Şubat 2027) | 1 |
| Laboratuvar entegrasyon arayüzleri | Yok (Mart 2027) | 2 |
| Görüntüleme (PACS) entegrasyonu | Yok (Mart 2027) | 1 |
| Kiracı ekleme ve ayırma | Yok (Nisan 2027) | 2 |
| Raporlama veri ambarı yükleme | Yok (Nisan 2027) | 1 |

- **İlerleme:** 12 kritik işlemden 6'sında kılavuz var (%50). Hedef %100 (30.04.2027, RIP-011).

---

## KAN-026

**Dış sızma testi yönetici özeti (2025, anonim) ve 2027 test planı** (A.8.29, A.8.8, A.8.34, A.5.35 | RSK-014 | Burak Ertürk)

| Alan | 2025 testi | Q1 2027 planı |
|---|---|---|
| Kapsam | Bulut HBYS web uygulaması, dış ağ | Aynı kapsam ve kiracılar arası erişim senaryoları, PAM |
| Bulgular | Kritik 0, Yüksek 0, Orta 1 (nesne düzeyinde yetkilendirme eksikliği, rapor modülü), Düşük 3 | |
| Kapanış | Orta bulgu 21 gün içinde kapatıldı ve yeniden test edildi. Düşük bulgular 60 gün içinde kapatıldı | |
| Test kuralları (A.8.34) | Test penceresi ve kapsam Genel Müdür onaylı; üretimde salt okuma test hesapları; müşteri verisi indirilmez | Aynı kurallar sözleşmeye eklenecek (TED-006) |

---

## KAN-027

**Mevzuat ve sözleşme gereksinimleri takip kaydı** (A.5.31, A.5.6 | RSK-006, RSK-012 | Leyla Sezer | Kasım 2026)

| Tarih | Kaynak | Konu | Lirvena'ya etkisi | Eylem |
|---|---|---|---|---|
| 02.11.2026 | Resmî Gazete takibi | Kişisel Sağlık Verileri Hakkında Yönetmelik değişiklikleri (Aralık 2025 ve Temmuz 2026) gözden geçirildi | Ürün işlevlerinde hasta başvuru süreçlerine etki olabilir | Ürün yönetimine bilgi notu, POL-004 gözden geçirmesinde dikkate alınacak |
| 09.11.2026 | Siber Güvenlik Başkanlığı duyuruları | 7545 sayılı Kanun ikincil düzenlemeleri | Bildirim biçimi ve süresi netleşince PRC-004 güncellenecek | Aylık takip |
| 16.11.2026 | Sektör derneği bülteni | Bakanlık entegrasyon duyuruları özeti | SND-2611-A ve B ile tutarlı | Yok |
| 19.11.2026 | Fidye yazılımı tatbikatı | Siber Güvenlik Başkanlığı iletişim kanalı bilgisi | İletişim listesi güncellendi | Tamam |
| 23.11.2026 | Müşteri ihalesi şartnamesi | Tedarikçiden ISO 27001 belgesi veya eşdeğer güvence beklentisi | GRK-13 teyit edildi | Yönetimin gözden geçirmesine girdi |

---

## KAN-028

**Güvenli ekran paylaşımı ve destek talebi eki saklama kuralı yapılandırması** (A.5.14, A.8.10 | RSK-005 | Murat Yener | 03.11.2026, güncellemeler 04.12.2026 ve 05.12.2026)

| Ayar | Değer |
|---|---|
| Ek saklama kuralı | Talep sisteminde eklerin oluşturulma tarihinden 30 gün sonra otomatik kalıcı silinmesi |
| Kuralın etkinleştirilmesi | 03.11.2026 (İSTİSNA-03 kapsamındaki yönetici yetkisiyle) |
| Kural kapsamı | 03.11.2026'da yalnız kural etkinleştirildikten sonra oluşturulan talepler. **04.12.2026'da tüm taleplere genişletildi** (BUL-001, DUF-002). 30 günden eski 112 ek aynı gün kalıcı silindi |
| Ek yükleme uyarısı | “Hasta verisi içeriyorsa maskeleyin” uyarısı OLY-002 sonrası eklendi (05.12.2026) |
| Onaylı ekran paylaşım aracı | Lisans alındı, devreye alma Ocak 2027. O zamana kadar PAM oturumu içindeki ekran görüntüleme kullanılıyor |

---

## KAN-029

**Ağ ayrımı yapılandırma özeti** (A.8.22, A.8.31 | RSK-004, RSK-002 | Ece Tunalı | 30.11.2026)

| Segment | Amaç | Başka segmentlere erişim | Durum |
|---|---|---|---|
| Üretim | Bulut HBYS uygulama ve veri tabanları | Yalnız yönetim segmentinden ve tanımlı servis portlarından | Uygulandı |
| Kiracı ayrımı | Her bulut müşterisinin veri tabanı ayrı şema ve ayrı veri tabanı kullanıcısıyla | Uygulama katmanında kiracı kimliği kontrolü | Uygulandı |
| Test ve demo | Maskeli veriyle test | Üretime erişim yok (maskeleme hattı servis hesabı hariç) | Uygulandı |
| Ofis | Çalışan cihazları | Kurumsal sistemlere yalnız VPN ile | Uygulandı |
| Yönetim | Yönetici erişimi, yedek sunucuları | Şu an üretimle aynı segmentte; ayrı yönetim segmenti Ocak 2027 | Kısmi (RIP-004) |

---

## KAN-030

**Temiz masa ve temiz ekran tur kontrol listesi** (A.7.7, A.5.36 | RSK-016 | Zeynep Koral | 26.11.2026)

| Kontrol | Bakılan | Bulgu |
|---|---|---|
| Kilitsiz bırakılmış ekran | 34 masa | 1 |
| Masada bırakılmış gizli belge | 34 masa | 1 (basılı teklif) |
| Yazıcıda bekleyen çıktı | 3 yazıcı | 1 |
| Kilitsiz arşiv dolabı | 4 dolap | 0 |
| **Toplam** | | **3** (hedef ayda 3 veya altı, RIP-016) |

- **Yapılan:** Bulgu sahiplerine aynı gün bilgi verildi.
- **Sonraki tur:** Aralık 2026.

---

## KAN-033

**Aylık zafiyet tarama özeti ve yama takip listesi** (A.8.8 | RSK-004, RSK-014 | Ece Tunalı | 30.11.2026)

Ekim 2026 taramasında bulunan ve son tarihi Kasım 2026'da dolan bulgular:

| Seviye | Bulgu | Hedef süre | Süresinde kapatılan | Geciken |
|---|---|---|---|---|
| Kritik | 2 | 7 gün | 2 | 0 |
| Yüksek | 11 | 30 gün | 10 | 1 (38 günde kapatıldı, test ortamı sunucusu, üretici yaması gecikti, telafi olarak ağ erişimi kısıtlandı) |
| **Toplam** | **13** | | **12 (%92,3)** | **1** |

- **KPI-01:** Kasım 2026 değeri %92,3 (hedef %90 veya üstü).
- **Kasım 2026 taraması:** Kritik 1, yüksek 9 yeni bulgu; son tarihleri Aralık 2026.
