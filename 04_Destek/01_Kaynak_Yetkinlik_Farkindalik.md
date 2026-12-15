# Kaynak, Yetkinlik ve Farkındalık Planı

**Doküman kodu:** LRV-DOC-006  
**Sürüm:** 1.1  
**Sahip:** İK ve İdari İşler Müdürü (yetkinlik), BGYS Yöneticisi (kaynak ve farkındalık)  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 10.12.2026  
**Gözden geçirme tarihi:** 05.11.2027 (kaynak planı yönetimin gözden geçirmesinde)  
**ISO 27001 ilişkisi:** 7.1, 7.2 ve 7.3

## Amaç

BGYS'nin kurulması, işletilmesi ve iyileştirilmesi için gereken insan, bütçe ve araç kaynaklarını; rollerin gerektirdiği yetkinlikleri ve tüm çalışanların farkındalık ihtiyaçlarını planlar.

## Kaynak planı

Kaynak ihtiyaçları risk işleme planından (REG-008) türetilmiştir. Bütçe kalemleri Genel Müdür tarafından 30.10.2026'da onaylanmıştır.

| İhtiyaç | Mevcut durum | Boşluk | Eylem | Sorumlu | Tarih |
|---|---|---|---|---|---|
| Ayrıcalıklı erişim yönetimi (PAM) | Yok; uzaktan destek ortak hesapla | RSK-001 Kritik | PAM lisansı ve 1 sistem uzmanının 3 ay zamanı (RIP-001) | BT Sistem Sorumlusu | 20.11.2026 kurulum, 31.03.2027 tam geçiş |
| EDR kapsamı | Sunucuların %70'i | Fidye yazılımı riski (RSK-004) | Ek EDR lisansı | BT Sistem Sorumlusu | 31.01.2027 |
| Değiştirilemez yedek depolama | Yok | Yedeklerin de şifrelenmesi riski | Depolama genişletme | Barındırma ve Operasyon Müdürü | 31.01.2027 |
| Kod imzalama anahtar kasası | Anahtar derleme sunucusunda dosya olarak | RSK-003 | Anahtar kasası hizmeti | Ürün Geliştirme Müdürü | 28.02.2027 |
| Dış sızma testi ve DAST aracı | Yılda 1 test, DAST yok | RSK-014 | Q1 2027 sızma testi, DAST aracı | Ürün Geliştirme Müdürü | 31.03.2027 |
| Oltalama simülasyonu aracı | Yok | RSK-009 | Yıllık abonelik | BT Sistem Sorumlusu | 15.11.2026 (tamam) |
| Bilgi güvenliği ekibi | 2 kişi (BGYS Yöneticisi, Bilgi Güvenliği Uzmanı) | Mesai dışı izleme ve artan kontrol yükü (İH-04) | Ek uzman kadrosu 2027 bütçe teklifi; yönetimin gözden geçirmesinde karara bağlanacak | Genel Müdür | 11.12.2026 (YGG) |
| İç tetkikçi yetkinliği | Kalite Yönetim Sorumlusu ISO 9001 tetkikçisi | ISO 27001 tetkik bilgisi | ISO 27001 iç tetkikçi eğitimi (EGT-006) | İK ve İdari İşler Müdürü | 27.10.2026 (tamam) |

## Yetkinlik matrisi

Yetkinlik değerlendirmesi 6 ayda bir İK ve birim müdürleri tarafından yapılır. Kanıtlar İK sisteminde tutulur.

| Rol | Gerekli bilgi ve beceri | Mevcut kanıt | Boşluk | Gelişim eylemi |
|---|---|---|---|---|
| BGYS Yöneticisi (Deniz Karaca) | ISO 27001 uygulama, risk yönetimi, KVKK temel bilgisi, olay yönetimi | ISO 27001 baş denetçi eğitimi sertifikası (2023), 8 yıl güvenlik deneyimi | Yok | Yıllık mevzuat güncelleme semineri |
| Bilgi Güvenliği Uzmanı (Selin Aydın) | Kontrol testi, zafiyet yönetimi, log analizi | Güvenlik uzmanlığı sertifikası, 4 yıl deneyim | Kontrol testi metodolojisi | BGYS Yöneticisinin gözetiminde ilk test turu (Kasım 2026) |
| İç tetkikçi (Hakan Uysal) | ISO 27001 maddeleri, tetkik teknikleri, örnekleme, tarafsızlık | ISO 9001 iç tetkikçi sertifikası, ISO 27001 iç tetkikçi eğitimi (EGT-006) | Uygulama deneyimi | İlk BGYS tetkikinde BGYS dışı bir gözlemciyle çalışma |
| Geliştiriciler (34) ve test ekibi (8) | Güvenli kodlama, yetkilendirme hataları, maskeli test verisi | EGT-003 katılım ve sınav sonuçları | 2 kişi eğitimi kaçırdı | Ocak 2027 telafi oturumu |
| Destek ekibi (18) | KVKK ve hasta verisi paylaşım kuralları, PAM kullanımı, olay bildirimi | EGT-002, EGT-005 katılım kayıtları | Yok | Olay sonrası hatırlatmalar |
| Barındırma ve operasyon ekibi (6) | Yedekleme ve geri yükleme, yama yönetimi, olay müdahalesi | Üretici eğitimleri, geri yükleme testi kayıtları | Değiştirilemez yedek ürünü bilgisi | Üretici eğitimi (Ocak 2027) |
| Entegrasyon ekibi (6) | Bakanlık veri tanımları ve servisleri, değişiklik yönetimi | Bakanlık entegrasyon deneyimi (10 yıl), KAN-020 | Yok | Haftalık duyuru takibi |
| Hukuk ve KVKK Sorumlusu | KVKK, sağlık verisi mevzuatı, sözleşme yönetimi | Avukatlık ruhsatı, KVKK eğitim sertifikası | 7545 sayılı Kanun ikincil mevzuatı | Mevzuat takibi (KAN-027) |
| Tüm çalışanlar | Politika, olay bildirimi, oltalama farkındalığı, kabul edilebilir kullanım | EGT-001 sınav sonuçları | Oltalama tıklama oranı %22 (HDF-02) | Üç aylık oltalama simülasyonu ve geri bildirim eğitimi |

## Farkındalık konuları

Farkındalık programı her yıl kasım ayında güncellenir ve şu konuları kapsar:

1. **Politika ve kişisel katkı:** POL-001'in özeti; her çalışanın hasta güvenliğine nasıl katkı verdiği; Lirvena'nın veri işleyen olarak sorumlulukları.
2. **Uygunsuzluğun sonuçları:** Hasta verisi ifşasının hastalar, müşteriler ve Lirvena için sonuçları; sözleşme cezaları; disiplin süreci (PRC-006).
3. **Olay bildirimi:** Neyin olay sayıldığı, nasıl ve ne kadar hızlı bildirileceği (PRC-004). Kendiliğinden bildirimin lehte değerlendirileceği.
4. **Oltalama ve kimlik bilgisi güvenliği:** Yapay zekâ destekli oltalama örnekleri, MFA bildirim yorgunluğu saldırıları, parola kasası kullanımı.
5. **Role özel konular:**
   - **Destek ekibi:** Ekran görüntüsü maskeleme, kişisel mesajlaşma yasağı, PAM kullanımı (POL-003, PRC-002).
   - **Geliştiriciler:** Güvenli kodlama, test ortamında gerçek veri yasağı (PRC-001, POL-004).
   - **Saha ekibi:** USB yasağı, şifreli aktarım kanalı, hastane ortamında temiz ekran.
   - **Yöneticiler:** Risk kabul yetkileri, erişim gözden geçirme sorumlulukları.

Farkındalık iletişimleri İletişim Planında (REG-013) planlanır. Eğitim kayıtları Eğitim Kaydında (REG-012) tutulur.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Zeynep Koral (İK ve İdari İşler Müdürü) ve Deniz Karaca (BGYS Yöneticisi) | Taslak | 30.10.2026 |
| Gözden geçiren | Hakan Uysal (Kalite Yönetim Sorumlusu) | Uygun | 03.11.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay (v1.0), Onay (v1.1) | 05.11.2026, 10.12.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 30.10.2026 | İlk taslak | Zeynep Koral |
| 1.0 | 05.11.2026 | Kaynak planı risk işleme planıyla eşleştirildi, onaylandı | Deniz Karaca |
| 1.1 | 10.12.2026 | Yetkinlik matrisi Kasım 2026 eğitim ve oltalama simülasyonu sonuçlarıyla güncellendi | Zeynep Koral |
