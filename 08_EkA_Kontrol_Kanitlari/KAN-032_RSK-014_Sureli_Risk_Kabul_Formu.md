# KAN-032 Süreli Risk Kabul Formu: RSK-014

> **SENTETİK KANIT.** Ders projesi için üretilmiştir.

| Alan | Değer |
|---|---|
| Kanıt ID | KAN-032 |
| Risk | RSK-014 HBYS web arayüzündeki güvenli olmayan kodlama nedeniyle kiracılar arası veya yetkisiz hasta kaydı erişimi |
| Varlık | VAR-002 Bulut müşterilerinin HBYS üretim veri tabanları |
| İşleme planı | RIP-014 (Azalt) |
| Risk sahibi | Burak Ertürk (Ürün Geliştirme Müdürü) |
| Doğal risk | Olasılık 3 × Etki 5 = 15 (Yüksek) |
| Hedeflenen artık risk | Olasılık 2 × Etki 5 = 10 (Yüksek) |
| Metodolojiye göre kabul yetkisi | Yüksek (10–16): İşleme zorunlu. İstisnai olarak Genel Müdür en çok 6 ay süreyle ve telafi edici kontrolle kabul edebilir (MET-001) |

## Neden artık risk Yüksek kalıyor

- **Etki değişmez:** Kiracılar arası erişim, çok sayıda hastanenin hasta verisini etkileyebileceği için etki 5'tir ve kontrollerle düşmez.
- **Olasılık sınırı:** Olasılığı 1'e indirecek kontroller (sürüm öncesi DAST, kiracı ayrımı test senaryoları ve dış sızma testi) ancak 2027 Q1 sonunda tamamlanabilecektir. Bu kontrollerden önce olasılık 2'de kalır.

## Telafi edici kontroller (kabul süresince)

1. **WAF kuralları:** Web uygulama güvenlik duvarında kiracı kimliği değiştirilmiş isteklere yönelik engelleme kuralları devreye alınır (15.11.2026).
2. **İzleme alarmı:** Bir kullanıcının kendi kiracısı dışındaki kayıt kimliklerine erişim denemesi için izleme alarmı kurulur (A.8.16, 20.11.2026).
3. **Kod güvenliği:** İki onaylı kod incelemesinde "nesne düzeyinde yetki ve kiracı kontrolü" maddesi zorunlu tutulur, SAST derleme hattında çalışır (A.8.28).

## Kabul koşulları

- **Geçerlilik:** 30.04.2027'ye kadar. Bu tarihte Genel Müdür yeniden karar verir; süre uzatımı için yeni gerekçe gerekir.
- **Ara gözden geçirme:** RIP-014'ün ilerlemesi 30.01.2027'de gözden geçirilir.
- **Kabulün düşmesi:** Telafi edici kontrollerden biri devre dışı kalırsa veya kiracılar arası erişim denemesi alarmı gerçek bir bulguya dönüşürse kabul derhal düşer ve risk Kritik olarak yeniden değerlendirilir.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Risk sahibi | Burak Ertürk (Ürün Geliştirme Müdürü) | Kabul önerisi | 29.10.2026 |
| Gözden geçiren | Deniz Karaca (BGYS Yöneticisi) | Uygun, telafi edici kontrollerle | 29.10.2026 |
| Kabul eden | Selim Akdağ (Genel Müdür) | Süreli kabul (30.04.2027'ye kadar) | 30.10.2026 |
