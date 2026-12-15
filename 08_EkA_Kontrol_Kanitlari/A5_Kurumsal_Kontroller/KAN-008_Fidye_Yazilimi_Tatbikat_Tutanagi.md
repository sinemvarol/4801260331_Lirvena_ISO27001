# KAN-008 Fidye Yazılımı Masa Başı Tatbikat Tutanağı

> **SENTETİK KANIT.** Tatbikat senaryosu hayalidir; gerçek bir saldırıyı veya sistem ayrıntısını yansıtmaz.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-008 |
| Kontroller | A.5.24, A.5.26, A.5.29, A.5.30 |
| Risk | RSK-004 |
| İşleme planı | RIP-004 |
| Tarih ve süre | 19.11.2026, 14:00–16:30 |
| Kolaylaştırıcı | Deniz Karaca (BGYS Yöneticisi) |
| Gözlemci | Hakan Uysal (Kalite Yönetim Sorumlusu) |
| Katılımcılar | Selim Akdağ (Genel Müdür), Ece Tunalı, Kaan Öztürk, Murat Yener, Leyla Sezer, Burak Ertürk, Selin Aydın |
| Bilgi sınıfı | Gizli |

## Senaryo

Bir cuma gecesi 02:40'ta izleme sistemi, bulut ortamındaki 4 veri tabanı sunucusunda olağandışı dosya değişikliği alarmı verir. 03:10'da 9 bulut müşterisinden 3'ü acil serviste HBYS'ye giriş yapamadığını bildirir. Sunucularda fidye notu bulunur. Senaryo 4 enjeksiyonla ilerletildi:

1. Saldırganın bir barındırma yöneticisi hesabını kullandığı anlaşılır.
2. Günlük yedeklerin bulunduğu depolama alanında da şifrelenmiş dosyalar görülür.
3. Bir yerel gazeteci Lirvena'yı arayarak "hastane verileri sızdırıldı mı" diye sorar.
4. Saldırgan, sızdırdığını iddia ettiği hasta verisinden örnek gönderir.

## Kararlar ve hesaplanan süreler

| Konu | Tatbikatta verilen karar |
|---|---|
| Seviye | Kritik. Genel Müdür 30 dakika içinde aranır, kriz toplantısı 1 saat içinde |
| Sınırlandırma | Barındırma yönetim ağı ve etkilenen sunucular ağdan ayrılır. Ele geçirilen yönetici hesabı ve tüm yönetici hesaplarının parolaları sıfırlanır |
| Kurtarma sırası | 1) Kimlik altyapısı temizlenir, 2) FKM'deki yedeklerin temizliği doğrulanır, 3) acil servisi olan müşteriler önce, 4) diğerleri. FKM kopyası temiz çıkarsa RTO 4 saat hedefi tutulabilir; çıkmazsa tutulamaz (değiştirilemez kopyanın önemi) |
| Müşteri bildirimi | İlk bilgilendirme 1 saat içinde (hizmet kesintisi). Kişisel veri sızıntısı iddiası doğrultusunda 24 saat içinde yazılı ihlal bildirimi |
| Siber Güvenlik Başkanlığı | Gecikmeksizin bildirim. Karar Genel Müdür onayıyla, kriz toplantısında |
| KVKK | Kurul bildirimi kararı veri sorumlusu müşterilerde; Lirvena tüm bilgileri 24 saat içinde sağlar |
| Medya | Yalnız Genel Müdür açıklama yapar. Hazır bekletme metni Hukuk ile hazırlanır |
| Fidye ödemesi | Ödenmez (yönetim kararı). Kolluk bilgilendirilir |

## Dersler ve eylemler

| No | Ders | Eylem | Sorumlu | Durum |
|---|---|---|---|---|
| D1 | Siber Güvenlik Başkanlığı bildirim kanalı için iletişim listesindeki bilgi güncel değildi | Liste güncellendi, üç ayda bir doğrulama PRC-004'te tanımlı | Deniz Karaca | Tamam (19.11.2026) |
| D2 | Kurtarma sırasında kimlik altyapısının ilk sırada olması gerektiği planda yazılı değildi | PLN-001 sürüm 2.0'a işlendi | Ece Tunalı | Tamam (25.11.2026) |
| D3 | Yedeklerin aynı yönetim alanında olması kurtarmayı riske atıyor | RIP-004 değiştirilemez kopya (Ocak 2027) teyit edildi | Ece Tunalı | Planlı |

## Görüşme notu (A.5.24 testi, 03.12.2026)

Selin Aydın, Ece Tunalı ve Murat Yener'e Kritik bir olayda ilk adımlarını sordu.
- **Ece Tunalı:** "Ağdan ayırma, kanıt kopyası, olay yöneticisini arama" yanıtını verdi.
- **Murat Yener:** "Etkilenen müşterilere 1 saat içinde ilk bilgilendirme, metni olay yöneticisiyle hazırlama" yanıtını verdi.

İki yanıt da PRC-004 ile uyumludur.

## İmzalar

| Rol | Ad soyad | Tarih |
|---|---|---|
| Kolaylaştırıcı | Deniz Karaca | 19.11.2026 |
| Gözlemci | Hakan Uysal | 19.11.2026 |
| Onay | Selim Akdağ (Genel Müdür) | 20.11.2026 |
