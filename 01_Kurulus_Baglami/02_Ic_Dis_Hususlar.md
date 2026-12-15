# İç ve Dış Hususlar

**Doküman kodu:** LRV-DOC-003  
**Sürüm:** 1.1  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 30.10.2026  
**Gözden geçirme tarihi:** 22.09.2027 (veya önemli değişiklikte)  
**ISO 27001 ilişkisi:** 4.1 ve ISO/IEC 27001:2022/Amd 1:2024

## Amaç

BGYS'nin amaçlanan sonucunu etkileyebilecek iç ve dış koşulları kaydeder. Her husus için etkiyi, sahibi ve izleme biçimini belirtir. Riske dönüşen hususlar risk kaydındaki kimlikleriyle bağlanmıştır.

**BGYS'nin amaçlanan sonucu:** Müşteri hastanelerin hasta verilerinin gizliliğini ve bütünlüğünü korumak, bulut hizmetinin sözleşmedeki kullanılabilirlik taahhütlerini karşılamak ve yasal yükümlülüklere uymak.

## Değerlendirme yöntemi

- **Dış hususlar:** PESTLE (politik, ekonomik, sosyal, teknolojik, yasal, çevresel) başlıklarıyla incelendi.
- **İç hususlar:** Kuruluş yapısı, kaynaklar, süreç olgunluğu ve teknoloji başlıklarıyla incelendi.

Girdiler şunlardır:
- 15.09.2026 tarihli yönetim atölyesi (Genel Müdür, birim müdürleri, BGYS Yöneticisi)
- Son 12 ayın destek ve olay kayıtları
- Müşteri şikâyetleri
- Mevzuat takibi

Her husus "fırsat" veya "tehdit" olarak işaretlendi. Tehditler risk değerlendirmesine girdi oldu. Hususlar yılda bir, ayrıca önemli bir değişiklikte gözden geçirilir; sonuçlar yönetimin gözden geçirmesine raporlanır.

## İç hususlar

| No | Husus | Bilgi güvenliği etkisi | Fırsat veya tehdit | Sahip | İzleme |
|---|---|---|---|---|---|
| İH-01 | Son iki yılda çalışan sayısı 55'ten 90'a çıktı; birçok süreç hâlâ gayriresmî | Erişim hakları, işe giriş ve ayrılış adımları tutarsız uygulanıyor (RSK-007, RSK-019) | Tehdit | İK ve İdari İşler Müdürü | Üç aylık erişim gözden geçirmesi, KPI-05 |
| İH-02 | Bulut müşteri sayısı 9'a ulaştı; 2027 hedefi 15 | Barındırma ortamı kritikleşiyor; tek bir saldırı birden çok hastaneyi etkileyebilir (RSK-004, RSK-014) | Tehdit ve fırsat | Barındırma ve Operasyon Müdürü | Aylık kapasite ve olay raporu |
| İH-03 | Uzaktan destek ekipçe ortak kullanılan hesaplarla yürütülüyor | Kim, ne zaman, hangi hastaneye bağlandı izlenemiyor (RSK-001) | Tehdit | Müşteri Destek Müdürü | HDF-01 ilerlemesi |
| İH-04 | Bilgi güvenliği ekibi 2 kişi | Kontrollerin işletimi birim müdürlerinin katkısına bağlı | Tehdit | Genel Müdür | Yönetimin gözden geçirmesinde kaynak değerlendirmesi |
| İH-05 | Çekirdek faturalama ve entegrasyon modüllerini az sayıda kıdemli geliştirici biliyor | Anahtar kişi ayrılırsa hata ve mevzuat değişiklikleri zamanında karşılanamaz (RSK-011) | Tehdit | Ürün Geliştirme Müdürü | Yetkinlik matrisi (6 ayda bir) |
| İH-06 | Hibrit çalışma (haftada 3 gün uzaktan) ve saha destek ekibinin hastanelerde çalışması | Uç nokta kaybı ve kontrolsüz veri taşıma riski (RSK-010, RSK-017) | Tehdit | BT Sistem Sorumlusu | MDM uyum raporu |
| İH-07 | ISO 9001 kalite yönetim sistemi 2019'dan beri çalışıyor | Doküman kontrolü, iç tetkik ve düzeltici faaliyet altyapısı BGYS ile ortak kullanılabilir | Fırsat | Kalite Yönetim Sorumlusu | Entegre iç tetkik programı |
| İH-08 | Bakanlık entegrasyonlarında 10 yılı aşkın deneyim | Mevzuat değişikliklerine hızlı uyum, müşteri güveni | Fırsat | Entegrasyon Ekip Lideri | Sürüm uyum kaydı |
| İH-09 | Test ortamına zaman zaman maskelenmemiş müşteri verisi kopyalanıyor | Gerçek hasta verisi daha zayıf korunan ortama çıkıyor (RSK-002) | Tehdit | Kalite ve Test Lideri | Aylık test veri tabanı taraması |

## Dış hususlar

| No | PESTLE | Husus | Bilgi güvenliği etkisi | Fırsat veya tehdit | Sahip | İzleme |
|---|---|---|---|---|---|---|
| DH-01 | Politik/Yasal | 7545 sayılı Siber Güvenlik Kanunu (RG 19.03.2025); sağlık kritik altyapı sektörleri arasında | Siber olay ve zafiyetleri Siber Güvenlik Başkanlığı'na bildirme yükümlülüğü; ikincil mevzuatla yükümlülüklerin artması bekleniyor (GRK-10) | Tehdit (uyum yükü) | Hukuk ve KVKK Sorumlusu | Aylık mevzuat takibi (KAN-027) |
| DH-02 | Yasal | 6698 sayılı KVKK ve Kişisel Sağlık Verileri Hakkında Yönetmelik (2019; Aralık 2025 ve Temmuz 2026 değişiklikleri) | Özel nitelikli veri için teknik ve idari tedbir yükümlülüğü; veri işleyen olarak sözleşmesel sorumluluk (GRK-06, GRK-08, RSK-012) | Tehdit | Hukuk ve KVKK Sorumlusu | Aylık mevzuat takibi |
| DH-03 | Yasal | Sağlık Bilgi Yönetim Sistemleri Hakkında Yönetmelik (RG 25.08.2022) | HBYS'nin Bakanlık veri tanımları, iş kuralları, sürüm notları ve veri gönderim servisleriyle uyumlu tutulması gerekir (GRK-07, RSK-006) | Tehdit | Entegrasyon Ekip Lideri | Haftalık Bakanlık duyuru takibi |
| DH-04 | Teknolojik | Sağlık sektörünü hedef alan fidye yazılımı saldırıları | Bulut müşterilerinde hizmet kesintisi ve veri kaybı (RSK-004) | Tehdit | Barındırma ve Operasyon Müdürü | Haftalık tehdit bülteni takibi |
| DH-05 | Teknolojik | Yazılım güncellemeleri ve açık kaynak bağımlılıkları üzerinden tedarik zinciri saldırıları | İmzalı bir güncellemeyle tüm müşterilere zararlı kod ulaşabilir (RSK-003) | Tehdit | Ürün Geliştirme Müdürü | Bağımlılık taraması raporları |
| DH-06 | Teknolojik | Yapay zekâ destekli, daha inandırıcı oltalama e-postaları | Kimlik bilgisi hırsızlığı (RSK-009) | Tehdit | BT Sistem Sorumlusu | Oltalama simülasyonu (KPI-02) |
| DH-07 | Ekonomik | Özel hastanelerde maliyet baskısı ve bulut modeline geçiş talebi | Bulut gelirinde artış fırsatı; barındırma riskinin büyümesi | Fırsat ve tehdit | Genel Müdür | Yıllık iş planı |
| DH-08 | Ekonomik/Pazar | Büyük hastane grupları ve kamu ihaleleri tedarikçiden ISO 27001 belgesi ve güvenlik anketi bekliyor | Rekabet avantajı; BGYS yatırımının iş gerekçesi (GRK-13) | Fırsat | Genel Müdür | Teklif süreçlerindeki talepler |
| DH-09 | Sosyal | Hasta mahremiyetine toplumsal hassasiyet; sağlık verisi sızıntılarının medyada geniş yer bulması | Bir ihlalin itibar etkisi yüksek | Tehdit | Genel Müdür | Medya ve sektör takibi |
| DH-10 | Tedarik zinciri | Birincil barındırmanın tek kolokasyon sağlayıcısına bağlı olması | Sağlayıcı kesintisi doğrudan müşteri kesintisine dönüşür (RSK-008, RSK-013) | Tehdit | Barındırma ve Operasyon Müdürü | Yıllık tedarikçi değerlendirmesi |
| DH-11 | Çevresel | Yaz aylarında aşırı sıcak dalgaları ve bölgesel enerji kesintileri | Veri merkezi soğutma ve enerji altyapısında arıza (RSK-008) | Tehdit | Barındırma ve Operasyon Müdürü | Sağlayıcı enerji/soğutma test raporu (KAN-013) |

## İklim değişikliği değerlendirmesi

**İklim değişikliği BGYS'nin amaçlanan sonucuna ulaşma kabiliyetini etkiliyor mu:** Evet

**Gerekçe ve bağlantılı riskler:**

1. **Kullanılabilirlik:** Bulut müşterilerinin HBYS'si İstanbul'daki tek bir kolokasyon veri merkezinde çalışıyor. Aşırı sıcak dalgaları soğutma kapasitesini zorlayabilir. Bu dönemlerde şebeke kesintileri ve jeneratöre bağımlılık artar. Kesinti, acil servislerde hasta kaydının yapılamaması anlamına gelir ve sözleşmedeki %99,5 erişilebilirlik taahhüdünü tehdit eder.
   - Bu nedenle **RSK-008** risk kaydına alındı.
   - Bağlı kontroller: A.7.5, A.7.11, A.5.30.
2. **İlgili taraf gereksinimi:** Müşterilerden bir hastane grubu, tedarikçi değerlendirme anketinde enerji verimliliği ve iklim kaynaklı kesintilere hazırlık beyanı istemektedir. Bu talep ilgili taraf kaydına **GRK-05** olarak işlendi (iklimle ilgili: Evet).
3. **Sınırlı etki:** Ankara ofisi bakımından iklim kaynaklı olayların (sel, aşırı sıcak) BGYS'ye etkisi sınırlıdır. Personel uzaktan çalışabilir ve ofiste üretim sistemi yoktur. Bu etki ayrı bir risk olarak kaydedilmedi; yıllık gözden geçirmede yeniden değerlendirilir.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 16.09.2026 |
| Gözden geçiren | Ece Tunalı (Barındırma ve Operasyon Müdürü) | Uygun | 19.09.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay (v1.0), Onay (v1.1) | 22.09.2026, 30.10.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 16.09.2026 | İlk taslak (yönetim atölyesi çıktıları) | Deniz Karaca |
| 1.0 | 22.09.2026 | İklim değerlendirmesi eklendi, onaylandı | Deniz Karaca |
| 1.1 | 30.10.2026 | Risk kaydı (RSK), gereksinim (GRK), KPI ve kanıt kimlikleri bağlandı | Deniz Karaca |
