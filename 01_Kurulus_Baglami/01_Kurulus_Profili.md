# Kuruluş Profili

**Doküman kodu:** LRV-DOC-001  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 22.09.2026  
**Gözden geçirme tarihi:** 22.09.2027  
**ISO 27001 ilişkisi:** 4.1

## Amaç

Lirvena Sağlık Bilişim A.Ş.'nin ne iş yaptığını, hangi bilgileri işlediğini ve BGYS'nin ulaşmak istediği sonucu etkileyen koşulları tanımlar. Bu belge bağlam, kapsam ve risk değerlendirmesinin ortak başlangıç noktasıdır.

> **Senaryo notu:** Lirvena Sağlık Bilişim A.Ş. ders projesi için kurgulanmış **hayali** bir kuruluştur. Kuruluş adı, kişi adları, müşteri sayıları, rakamlar ve teknik ayrıntılar uydurmadır; gerçek bir firmayı, hastaneyi veya kişiyi temsil etmez. Belgede gerçek parola, IP adresi, kişisel veri veya güvenlik açığı ayrıntısı yoktur. Kuruluş ISO 27001 sertifikalı değildir ve bu proje bir uygunluk beyanı değildir.

## Kuruluş kimliği

- **Kuruluş adı:** Lirvena Sağlık Bilişim A.Ş. (kısaltma: LRV)
- **Gerçek veya hayali:** Hayali
- **Sektör:** Sağlık bilişimi, hastane bilgi yönetim sistemi (HBYS) yazılımı
- **Kuruluş yılı:** 2014
- **Çalışan sayısı:** 90

| Birim | Kişi |
|---|---|
| Yazılım geliştirme | 34 |
| Entegrasyon (Bakanlık ve SGK servisleri) | 6 |
| Kalite ve test | 8 |
| Müşteri destek (12 uzaktan, 6 saha) | 18 |
| Barındırma ve operasyon | 6 |
| BT (kurum içi sistemler) | 2 |
| Bilgi güvenliği | 2 |
| Satış ve proje yönetimi | 7 |
| İK, idari işler, finans ve hukuk | 6 |
| Genel Müdür | 1 |

- **Yerleşkeler ve uzaktan çalışma modeli:** Ankara'da tek katlı genel merkez ofisi. Personel hibrit çalışır: haftada 2 gün ofis, 3 gün uzaktan. Saha destek ekibi müşteri hastanelerinde de çalışır. Bulut hizmeti İstanbul'daki bir kolokasyon veri merkezinde kiralanan kabinlerden verilir. Felaket kurtarma sahası Ankara'da, farklı bir sağlayıcının veri merkezindedir.
- **Temel ürün ve hizmetler:**
  - **Lirvena HBYS:** Hasta kabul, poliklinik, yatan hasta, acil servis, laboratuvar ve görüntüleme entegrasyonları, eczane-stok, faturalama ve raporlama modüllerinden oluşan hastane bilgi yönetim sistemi.
  - **Kurulum modelleri:** 17 müşteride ürün hastanenin kendi sunucularında çalışır (yerinde kurulum). 9 müşteri ise Lirvena'nın barındırdığı bulut sürümünü kullanır.
  - **Hizmetler:** Uzaktan ve yerinde destek, sürüm güncellemeleri, Bakanlık ve SGK servislerine entegrasyon bakımı, bulut müşterileri için barındırma ve yedekleme.
- **Müşteriler:** 26 özel hastane, tıp merkezi ve poliklinik. Bulut müşterilerinin veri tabanlarında yaklaşık 1,2 milyon hasta kaydı bulunur.
- **Yıllık ciro:** Yaklaşık 180 milyon TL. Bu değer, risk metodolojisindeki finansal etki eşiklerinin dayanağıdır.

## İş modeli ve kritik süreçler

Lirvena'nın geliri lisans, yıllık bakım-destek sözleşmeleri ve bulut abonelik ücretlerinden gelir. Aşağıdaki süreçler gelir, yasal yükümlülük ve hizmet sürekliliği açısından kritiktir:

1. **Ürün geliştirme ve sürüm yönetimi:** Yeni özellikler, hata düzeltmeleri ve Bakanlık sürüm notlarına uyum değişiklikleri müşterilere imzalı güncelleme paketleriyle dağıtılır. Bir güncellemedeki hata ya da zararlı kod tüm müşterileri aynı anda etkiler.
2. **Bakanlık ve SGK entegrasyonları:** HBYS, hastane adına e-Nabız/Sağlık.NET ve MEDULA servislerine veri gönderir. Uyum gecikirse hastanelerde provizyon alınamaz ve faturalama durur.
3. **Bulut barındırma ve işletim:** Bulut müşterilerinin HBYS'si 7/24 çalışmak zorundadır. Sözleşmelerde aylık %99,5 erişilebilirlik, 4 saat kurtarma süresi (RTO) ve 1 saat veri kaybı toleransı (RPO) taahhüt edilmiştir.
4. **Uzaktan ve yerinde destek:** Destek ekibi, yerinde kurulumlu hastanelerin sunucularına uzaktan bağlanarak sorun çözer. Bu erişim hastanelerin hasta verisine ulaşabilen en hassas arayüzdür.
5. **Satış ve sözleşme yönetimi:** Müşteri sözleşmeleri ve veri işleme sözleşmeleri, KVKK kapsamındaki veri işleyen yükümlülüklerini belirler.

**KVKK rolleri:** Hasta verileri bakımından müşteri hastaneler **veri sorumlusu**, Lirvena ise **veri işleyendir**. Kendi çalışanlarının verileri bakımından Lirvena veri sorumlusudur.

## Bilgi ve teknoloji ortamı

| Alan | Özet |
|---|---|
| Kritik bilgi türleri | Hastaların kişisel sağlık verileri (özel nitelikli), HBYS kaynak kodu, kod imzalama anahtarı, müşteri sözleşmeleri, Bakanlık/SGK servis yapılandırmaları, personel özlük bilgileri |
| Uygulamalar | Lirvena HBYS (çok kiracılı bulut sürümü ve yerinde kurulum sürümü), kurum içi kod deposu ve sürekli entegrasyon hattı, destek talep sistemi, dizin hizmeti |
| Bulut ve dış hizmetler | Yurt içi veri yerleşimli kurumsal e-posta ve işbirliği platformu (SaaS), SMS gönderim sağlayıcısı (randevu hatırlatma), kolokasyon veri merkezi, FKM veri merkezi, dış kaynaklı mali müşavirlik |
| Ağlar | Ofis ağı, veri merkezi üretim, test ve yönetim segmentleri, müşteri hastanelere uzaktan destek VPN bağlantıları |
| Uç noktalar | 90 dizüstü bilgisayar (Kasım 2026 itibarıyla tam disk şifrelemeli), şirket akıllı telefonları (satış ve destek yöneticileri) |
| Geliştirme ortamı | Kurum içi kod deposu, derleme sunucuları, test ve demo ortamları (veri merkezi test segmentinde) |

## Güvenlik varsayımları

Senaryoda Eylül 2026 başlangıç durumu için aşağıdakiler kabul edilmiştir. Bu varsayımlar risk kaydındaki "mevcut kontroller" sütununun dayanağıdır.

**Mevcut olanlar:**
- ISO 9001 kalite yönetim sistemi 2019'dan beri çalışıyor. Doküman kontrolü ve iç tetkik altyapısı BGYS ile entegre kullanılıyor.
- Ofiste kartlı giriş sistemi var.
- Sunucularda günlük yedek alınıyor.
- MFA yalnız yönetici hesaplarında kullanılıyor.
- Dizüstü bilgisayarların yaklaşık %60'ında disk şifrelemesi var.
- Kurumsal e-posta filtreleme var.
- Yılda bir dış sızma testi yaptırılıyor.

**Başlangıçta eksik olanlar (Eylül 2026):**
- Uzaktan destek, ekipçe ortak kullanılan hesaplarla yapılıyor.
- Test ortamına zaman zaman maskelenmemiş müşteri verisi kopyalanıyor.
- Yedeklerin geri yüklenmesi düzenli test edilmiyor.
- Tedarikçiler bilgi güvenliği açısından değerlendirilmiyor.
- Bazı eski müşteri sözleşmelerinde veri işleme eki yok.

**Sınırlar ve bilinmeyenler:**
- Yerinde kurulumlu müşterilerin altyapı güvenliği (güvenlik duvarı, yama, yedek) müşterinin sorumluluğundadır. Lirvena bu ortamları denetleyemez; yalnız kendi erişim yöntemini ve sözleşme yükümlülüklerini yönetir.
- Veri merkezlerinin fiziksel güvenliği sağlayıcı kontrolündedir. Lirvena bunu sözleşme, rapor ve ziyaretlerle izler.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 10.09.2026 |
| Gözden geçiren | Burak Ertürk (Ürün Geliştirme Müdürü) | Uygun | 17.09.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 22.09.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 10.09.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 22.09.2026 | Yönetim onayı ile yayımlandı | Deniz Karaca |
