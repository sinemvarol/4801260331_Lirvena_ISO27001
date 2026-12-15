# KAN-002 Q4-2026 Erişim Hakları Gözden Geçirme Tutanağı

> **SENTETİK KANIT.** Ders projesi için üretilmiştir. Hesap ve kişi kodları anonimdir; gerçek bir kuruluşa ait değildir.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-002 |
| Kontroller | A.8.2, A.5.18, A.5.15 |
| Riskler | RSK-001, RSK-007, RSK-019 |
| Dönem | Q4-2026 (ilk üç aylık gözden geçirme) |
| Tarih | 20–24.11.2026 |
| Koordinatör | Kaan Öztürk (BT Sistem Sorumlusu) |
| Bilgi sınıfı | Gizli |

## Kapsam ve katılımcılar

| Sistem | Gözden geçiren varlık sahibi | Hesap sayısı | Ayrıcalıklı | Uygun | Uygun değil |
|---|---|---|---|---|---|
| Dizin hizmeti | Kaan Öztürk | 112 (90 kullanıcı + 22 servis/yönetici) | 14 | 14 | 0 |
| Barındırma ve veri tabanı yönetimi | Ece Tunalı | 18 | 12 | 12 | 0 |
| Kod deposu ve derleme hattı | Burak Ertürk | 46 | 9 | 7 | 2 (SVC-11, SVC-12 sahipsiz) |
| Uzaktan destek (VPN ve PAM) | Murat Yener | 21 | 11 | 11 | 0 |
| Acil erişim hesabı | Deniz Karaca | 1 | 1 | 1 | 0 |
| İK paylaşım klasörü | Zeynep Koral | 3 (RIP-019 sonrası) | 0 | 3 | 0 |
| **Toplam ayrıcalıklı** | | | **47** | **45** | **2** |

## Bulgular

1. **SVC-11 ve SVC-12:** Kod deposunda yönetici yetkili iki servis hesabı. 2024'te kaldırılan eski test otomasyonuna ait oldukları anlaşıldı. Son kullanım tarihleri Mart 2024. Sahibi ve onay kaydı yok. **Karar:** Devre dışı bırakılacak (26.11.2026'da yapıldı), 30 gün sonra silinecek.
2. **İK paylaşım klasörü:** RIP-019 sonrası erişim 3 kişiyle sınırlı. Uygun.
3. **Uzaktan destek:**
   - **Ortak hesap:** Eski ortak VPN hesabı, geçişi tamamlanmamış müşteriler için kişiye özel hesaplarla değiştirildi. Ortak hesap 25.11.2026'da kapatıldı.
   - **Kapatma gecikmesi:** 15.11.2026'da kapatılan AYR-2611-01 hesabının kapatma tarihi, ayrılış tarihine göre geç bulundu. Konu A.8.2 kontrol testine (KAN-023 ile) aktarıldı.

## İmzalar

| Rol | Ad soyad | Tarih |
|---|---|---|
| Koordinatör | Kaan Öztürk | 24.11.2026 |
| Gözden geçiren varlık sahipleri | Ece Tunalı, Burak Ertürk, Murat Yener, Deniz Karaca, Zeynep Koral | 20–24.11.2026 |
| Onay | Deniz Karaca (BGYS Yöneticisi) | 24.11.2026 |
