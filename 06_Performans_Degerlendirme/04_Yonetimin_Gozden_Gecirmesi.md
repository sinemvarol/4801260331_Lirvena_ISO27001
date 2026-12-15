# Yönetimin Gözden Geçirmesi Tutanağı

**Doküman kodu:** LRV-MGT-001  
**Sürüm:** 1.0  
**Sahip:** Genel Müdür  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 14.12.2026  
**Gözden geçirme tarihi:** Sonraki toplantı 18.03.2027 (TET-002 sonrası), ardından altı ayda bir  
**ISO 27001 ilişkisi:** 9.3

## Amaç

Lirvena üst yönetiminin BGYS'nin uygunluğunu, yeterliliğini ve etkinliğini değerlendirdiğini ve iyileştirme, değişiklik ve kaynak kararları aldığını kanıtlar.

## Toplantı bilgileri

- **Tarih:** 11.12.2026, 10:00–12:30
- **Başkan:** Selim Akdağ (Genel Müdür)
- **Katılımcılar:**
  - Deniz Karaca (BGYS Yöneticisi, girdileri sundu)
  - Ece Tunalı, Burak Ertürk, Murat Yener, Zeynep Koral, Leyla Sezer
  - Hakan Uysal (iç tetkikçi, tetkik sonuçları için)
- **Gözden geçirme dönemi:** BGYS'nin başlangıcı (01.09.2026) – 10.12.2026. Bu, ilk yönetimin gözden geçirmesidir.

## Girdiler

| Girdi | Sunulan bilgi ve eğilim | Kaynak/kanıt |
|---|---|---|
| Önceki kararların durumu | İlk toplantı olduğu için önceki YGG kararı yok. 30.10.2026 risk değerlendirmesi onay toplantısının 7 kararından 6'sı tamamlandı, 1'i (RSK-014 süreli kabulün izlenmesi) sürüyor | REG-019 (30.10.2026 tutanağı) |
| İç ve dış husus değişiklikleri | Yeni dış husus yok. 7545 sayılı Kanunun ikincil düzenlemeleri izleniyor. İklim değerlendirmesi geçerli: Temmuz 2026 kabin sıcaklık alarmları riski doğruladı. İç husus: bulut müşteri sayısının 2027'de 15'e çıkması planı teyit edildi | DOC-003, KAN-013, KAN-027 |
| İlgili taraf gereksinimleri | Bir ihale şartnamesinde ISO 27001 belgesi veya eşdeğer güvence beklentisi (GRK-13 teyit). GRK-05 (iklim kaynaklı kesintiye hazırlık beyanı) için müşteri yanıt bekliyor | REG-005, KAN-027 |
| Uygunsuzluk ve düzeltici faaliyet | 2 uygunsuzluk. DUF-001 (A.8.2 testi: ayrılış hesabının 9 gün geç kapatılması) uygulamada, ilk sonuçlar olumlu. DUF-002 (BUL-001: eski destek ekleri) anlık düzeltme yapıldı, düzeltici faaliyet uygulamada | REG-017 |
| İzleme ve ölçme | 6 KPI'dan 3'ü hedefte (KPI-01 %92,3, KPI-04 %100, KPI-06 %100). KPI-02 başlangıç değeri %22. KPI-03 %93,6 ve KPI-05 Kasım %75 hedef altında (DUF-001). KPI-04 hedefte ancak Aralık testinde RTO payı 40 dakikaya indi | REG-015, KAN-015 |
| Tetkik sonuçları | TET-001: majör uygunsuzluk yok, 1 minör uygunsuzluk (BUL-001), 1 gözlem (BUL-002), 1 iyileştirme fırsatı (BUL-004), 1 uygunluk teyidi (BUL-003) | AUD-001 |
| Kontrol testleri | 12 kontrolden 11'i test edilen kapsamda etkili, A.8.2 kısmen etkili | DOC-011 |
| Hedeflerin durumu | HDF-01 %18 (pilot sürüyor, plana uygun). HDF-02 başlangıç %22. HDF-03 hedefte. HDF-04 hedefte (0 bulgu) | REG-009 |
| İlgili taraf geri bildirimi | OLY-002 bildirimine müşteri hastaneden olumlu yanıt (02.12.2026). PAM pilotu müşterilerinden (M03, M08, M14) onay akışının hızlı olduğu geri bildirimi. Bir müşteri acil pencerenin 2 saatten 4 saate çıkarılmasını istedi | REG-011, Müşteri Destek Müdürü raporu |
| Risk ve işleme planı | 19 risk. Doğal: 1 Kritik, 13 Yüksek, 5 Orta. Hedef artık: 1 Yüksek (RSK-014, süreli kabul), 13 Orta, 5 Düşük. 19 işleme planından 9'u tamamlandı, 10'u sürüyor, hedef tarihi geçen yok. RDG-002 ve RDG-003 gözden geçirmeleri | REG-001, REG-008, REG-014 |
| Olaylar | 2 olay (OLY-001 oltalama, OLY-002 destek talebinde hasta verisi). İkisi de Orta seviyede, zamanında kapatıldı | REG-011 |
| İyileştirme fırsatları | IYL-001..IYL-006 | REG-018 |
| Kaynak yeterliliği | Bilgi güvenliği ekibi 2 kişi. Kontrol testleri, olay yönetimi ve DEG-001 aynı dönemde yükü artırdı. Mesai dışı izleme yok | DOC-006 |

## Değerlendirme

**BGYS'nin uygunluğu, yeterliliği ve etkinliği:**
- **Uygunluk:** BGYS Lirvena'nın amacı ve riskleri için uygundur.
- **Yeterlilik:** Belgeleme ve risk yönetimi yeterli düzeydedir.
- **Etkinlik:** İki önemli işleme planı (ayrılış iş akışı ve ek silme kuralı) devreye alındıktan sonra beklenen sonucu vermemiştir. Bu, "uygulandı" ile "etkili" arasındaki farkın düzenli testle izlenmesi gerektiğini göstermektedir. Bu nedenle etkinlik henüz tam kanıtlanmamıştır; kontrol testleri ve tetkik bu boşlukları zamanında yakalamıştır.

## Kararlar ve çıktılar

| Karar ID | İyileştirme veya değişiklik | Sorumlu | Kaynak | Termin | İzleme |
|---|---|---|---|---|---|
| YGG-001 | **Kaynak:** Bilgi güvenliği ekibine 1 ek uzman kadrosu açılması. Görevleri: mesai dışı izleme nöbet planı (OPS-001) ve kontrol testleri | Genel Müdür, İK ve İdari İşler Müdürü | 2027 personel bütçesi (onaylandı) | İşe başlama 31.03.2027 | IYL-003, DOC-006 kaynak planı |
| YGG-002 | **Değişiklik:** Geri yükleme altyapısının iyileştirilmesi. Paralel geri yükleme ve daha hızlı yedek depolama katmanı. Yeni bulut müşterisi kabul edilmeden önce o müşterinin büyüklüğünde geri yükleme süresi testi zorunlu | Barındırma ve Operasyon Müdürü | 2027 yatırım bütçesi (onaylandı) | 30.06.2027 | IYL-005, KPI-04 |
| YGG-003 | DUF-001 ve DUF-002 onaylandı. DUF-001 nihai etkinlik doğrulaması TET-002'de yapılacak. Tüm işleme planı eylemlerine "devreye alma sonrası doğrulama" adımı eklenecek (DUF-002'den çıkan ders) | BGYS Yöneticisi | Mevcut | 31.12.2026 (OPS-001 v1.1 ile tamamlandı) | REG-017, REG-008 |
| YGG-004 | RSK-014 süreli kabulünün 30.04.2027'ye kadar devamı onaylandı. Q1 2027 sızma testi bütçesi teyit edildi | Ürün Geliştirme Müdürü | Mevcut bütçe | 30.04.2027 | KAN-032, RIP-014 |
| YGG-005 | Kapsam ve politika değişmedi. İklim değerlendirmesi geçerli. GRK-05 kapsamında müşteriye iklim kaynaklı kesintiye hazırlık beyanı gönderilecek. Beyanda KAN-013, PLN-001 ve 14.03.2027 FKM tatbikat planı kullanılacak | Barındırma ve Operasyon Müdürü | Mevcut | 15.01.2027 | REG-005 |
| YGG-006 | Bir müşterinin acil pencereyi 4 saate çıkarma talebi **reddedildi**. Gerekçe: RSK-001 artık riskinin dayanağı zaman sınırlı erişimdir. Bunun yerine acil pencere içinde müşteri onayıyla bir kez uzatma hakkı tanınacak (PRC-002 v1.1) | Müşteri Destek Müdürü | Mevcut | 31.01.2027 | PRC-002 |
| YGG-007 | SMS sağlayıcısı (TED-004) veri işleme sözleşmesini 31.12.2026'ya kadar imzalamazsa alternatif sağlayıcı seçim süreci başlatılacak | İK ve İdari İşler Müdürü | Mevcut | 31.12.2026 | REG-010 |
| YGG-008 | 2027 hedefleri: HDF-01..HDF-04 sürdürülecek. Mart 2027 toplantısına "mesai dışı Kritik olaylarda ilk yanıt süresi" hedefi önerilecek. Belgelendirme denetimine hazırlık takvimi: TET-003 Haziran 2027 | BGYS Yöneticisi | Mevcut | 18.03.2027 | REG-009 |

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Tutanak | 11.12.2026 |
| Gözden geçiren | Hakan Uysal (Kalite Yönetim Sorumlusu) | Uygun | 14.12.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 14.12.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 14.12.2026 | İlk yönetimin gözden geçirmesi tutanağı | Deniz Karaca |
