# Bilgi Güvenliği Politikası

**Doküman kodu:** LRV-POL-001  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 01.10.2026  
**Gözden geçirme tarihi:** 01.10.2027 (veya yönetimin gözden geçirmesi kararıyla)  
**ISO 27001 ilişkisi:** 5.1 ve 5.2

## Amaç

Lirvena üst yönetiminin bilgi güvenliğine bakışını, uygulanabilir gerekliliklere uyma ve sürekli iyileştirme taahhüdünü belirler. Bu politika, konuya özgü politikaların (POL-002, POL-003, POL-004) ve prosedürlerin üst belgesidir.

## Politika bildirimi

Lirvena, hastanelerin hastalarına hizmet verirken kullandığı yazılımı geliştirir ve işletir. Bu nedenle bizim için bilgi güvenliği, hasta güvenliğinin bir parçasıdır. Ürünümüzde ve hizmetlerimizde işlenen hasta verilerini müşterilerimizin bize emaneti olarak görürüz.

Bu verilerin yalnız yetkili kişilerce, yalnız gerektiği kadar görülmesini; değiştirilmeden ve doğru biçimde saklanmasını; hastanelerin ihtiyaç duyduğu anda erişilebilir olmasını sağlamak için risk temelli bir bilgi güvenliği yönetim sistemi işletiriz.

Genel Müdür, bu sistemin kaynaklarını sağlamayı, hedeflerini iş stratejisiyle uyumlu tutmayı ve yılda en az bir kez performansını gözden geçirmeyi taahhüt eder. Her çalışan, rolüne düşen güvenlik kurallarına uymaktan ve fark ettiği olayı gecikmeden bildirmekten sorumludur.

## İlkeler

- **Gizlilik:** Hasta verisi "çok gizli" sınıfındadır. Hasta verisine erişim kişiye özel hesapla, iş gereği kadar ve kayıt altında verilir. Destek amacıyla görülen veri hiçbir kişisel uygulamaya, taşınabilir belleğe veya onaysız kanala aktarılmaz. Test ve geliştirme ortamlarında gerçek hasta verisi kullanılmaz.
- **Bütünlük:** Ürüne giren her değişiklik incelenir, test edilir ve imzalı paketle dağıtılır. Bakanlık ve SGK'ya giden veri, yürürlükteki veri tanımlarına ve iş kurallarına göre üretilir.
- **Kullanılabilirlik:** Bulut müşterilerine verdiğimiz erişilebilirlik ve kurtarma taahhütleri (aylık %99,5; RTO 4 saat; RPO 1 saat) yedekleme, yedeklilik ve düzenli tatbikatlarla güvence altına alınır. İklim kaynaklı aşırı sıcak ve enerji kesintisi senaryoları bu planlamaya dahildir.
- **Risk temelli karar verme:** Kontroller, onaylı risk metodolojisine (MET-001) göre yapılan değerlendirmelerle seçilir. Metodolojideki eşiklerin üzerindeki riskler yetkili rolün onayı olmadan kabul edilmez.
- **Yasal, düzenleyici ve sözleşmesel uyum:** Uyum sağlanacak gereklilikler şunlardır:
  - 6698 sayılı KVKK ve Kişisel Sağlık Verileri Hakkında Yönetmelik
  - Sağlık Bilgi Yönetim Sistemleri Hakkında Yönetmelik
  - 7545 sayılı Siber Güvenlik Kanunu
  - Müşterilerimizle imzaladığımız veri işleme ve gizlilik sözleşmeleri

  Gereklilikler REG-005 kaydında izlenir.
- **Sürekli iyileştirme:** Olaylar, kontrol testleri, iç tetkikler ve ölçüm sonuçları iyileştirme fırsatı olarak ele alınır. Uygunsuzluklar kök nedeniyle birlikte düzeltilir.

## Hedefler için çerçeve

- Bilgi güvenliği hedefleri her yıl yönetimin gözden geçirmesinde, bu politikanın ilkelerinden ve en yüksek risklerden türetilerek belirlenir.
- Her hedefin şu bilgileri olur:
  - ölçülebilir bir göstergesi (KPI)
  - başlangıç ve hedef değeri
  - sorumlusu
  - kaynağı
  - son tarihi
- 2026–2027 dönemi hedefleri REG-009 (03_Planlama/06_BGYS_Hedefleri.csv) kaydındadır.
- Hedeflerin ilerlemesi aylık izlenir, üç ayda bir Genel Müdüre raporlanır.

## Roller ve yetkiler

| Rol | Bu politika kapsamındaki yetki ve sorumluluk |
|---|---|
| Genel Müdür | BGYS'nin hesabını verir; politika, kapsam, SoA ve yüksek riskleri onaylar; kaynak sağlar |
| BGYS Yöneticisi | BGYS'yi işletir; risk değerlendirmesini kolaylaştırır; orta düzey artık riskleri kabul eder; performansı Genel Müdüre raporlar |
| Risk ve varlık sahipleri (birim müdürleri) | Kendi alanlarındaki riskleri ve işleme planlarını yürütür; düşük düzey riskleri kabul eder |
| Kalite Yönetim Sorumlusu | İç tetkiki yürütür; BGYS işletiminde görev almadığı için tarafsızdır |
| Tüm çalışanlar | Politikalara uyar, eğitimlere katılır, olayları bildirir |

Ayrıntılı sorumluluk dağılımı REG-006 (RACI) kaydındadır.

## Duyuru ve erişim

- **Çalışanlar:** Politika kurum içi bilgi portalında yayımlanır. Yeni çalışanlar ilk iş haftasında okuyup elektronik onay verir. Mevcut çalışanlar her sürüm değişikliğinde yeniden onaylar.
- **Müşteriler ve tedarikçiler:** Talep halinde politikanın özeti paylaşılır. Bu ilgili taraflar politikanın tamamını değil, kendilerini ilgilendiren yükümlülükleri sözleşme maddeleri aracılığıyla alır.
- **Kamuya açıklık:** Politika kamuya açık değildir; özeti web sitesinde yayımlanır.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 23.09.2026 |
| Gözden geçiren | Leyla Sezer (Hukuk ve KVKK Sorumlusu) | Uygun | 28.09.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 01.10.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 23.09.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 01.10.2026 | Yayımlandı | Deniz Karaca |
