# BGYS Kapsamı

**Doküman kodu:** LRV-DOC-002  
**Sürüm:** 1.1  
**Sahip:** Genel Müdür  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 30.10.2026  
**Gözden geçirme tarihi:** 15.09.2027 (veya hizmet, yerleşke ya da önemli teknoloji değişikliğinde)  
**ISO 27001 ilişkisi:** 4.3

## Amaç

BGYS'nin sınırlarını, uygulanabilirliğini, arayüzlerini ve kapsam dışı bırakılan unsurların gerekçesini tanımlar.

## Kapsam bildirimi

Lirvena Sağlık Bilişim A.Ş.'nin bilgi güvenliği yönetim sistemi şu faaliyetleri kapsar:

- Lirvena HBYS ürününün tasarımı, geliştirilmesi, test edilmesi, sürüm yönetimi ve müşterilere dağıtımı
- Bulut müşterileri için barındırma, işletim ve yedekleme hizmetleri
- Müşteri hastanelere verilen uzaktan ve yerinde destek hizmetleri

Kapsam, bu faaliyetlerde işlenen hasta sağlık verilerini, kaynak kodu ve müşteri bilgilerini içerir. Fiziksel olarak şunları kapsar:
- Ankara genel merkez ofisi
- İstanbul birincil veri merkezinde ve Ankara felaket kurtarma veri merkezinde kiralanan kabinler
- Hibrit çalışan personelin uzaktan çalışma ortamları

Uygulanabilirlik Bildirgesi sürüm 1.0 (REG-002) esas alınır.

## Fiziksel sınırlar

| Yer | Kapsamdaki unsur | Not |
|---|---|---|
| Ankara genel merkez ofisi | Tüm ofis alanı, ağ dolabı, arşiv dolapları | Üretim sunucusu yoktur |
| İstanbul kolokasyon veri merkezi | Lirvena'ya ait 3 kabin (sunucu, depolama, ağ) | Bina ve çevre güvenliği sağlayıcıdadır; Lirvena kabin erişimini ve sözleşmeyi yönetir |
| Ankara FKM veri merkezi | Lirvena'ya ait 1 kabin | Farklı sağlayıcı |
| Uzaktan çalışma ortamları | Personelin evden çalışırken kullandığı şirket cihazları | Ev ağının kendisi kapsam dışıdır; cihaz ve bağlantı kuralları (POL-003) kapsam içidir |
| Müşteri hastaneler (saha destek) | Saha personelinin taşıdığı şirket cihazları ve yürüttüğü işlemler | Hastane binası ve altyapısı kapsam dışıdır |

## Teknolojik sınırlar

- **Kapsam içi:** Lirvena HBYS'nin bulut sürümü (üretim, test ve demo ortamları), kurum içi kod deposu ve derleme hattı, güncelleme dağıtım sunucusu, uzaktan destek altyapısı (VPN geçidi, atlama sunucusu, ayrıcalıklı erişim yönetimi), destek talep sistemi, dizin hizmeti, yedekleme sistemleri, kurumsal e-posta ve işbirliği platformu (SaaS hizmeti olarak), çalışan dizüstü ve şirket telefonları.
- **Yerinde kurulumlu müşteriler:** Bu 17 müşterinin sunucuları Lirvena'nın varlığı değildir. Lirvena bu ortamlarda yalnız kendi uzaktan erişim yönteminden ve kendi dağıttığı yazılımın güvenliğinden sorumludur.

## Kurumsal sınırlar

- **Kapsam içi:** Tüm birimler ve 90 çalışanın tamamı.
- **Dış hizmet sağlayıcılar (kapsam içi arayüz):** Kolokasyon veri merkezi, FKM veri merkezi, e-posta SaaS sağlayıcısı, SMS gönderim sağlayıcısı, mali müşavirlik firması. Bu sağlayıcılar kapsamın parçası değildir; ilişkileri A.5.19–A.5.22 kontrolleriyle yönetilir.
- Lirvena'nın bağlı ortaklığı veya grup şirketi yoktur.

## Arayüzler ve bağımlılıklar

| Dış veya iç taraf | Arayüz | Bağımlılık | Güvenlik sorumluluğu |
|---|---|---|---|
| Yerinde kurulumlu müşteri hastaneler | Uzaktan destek VPN ve atlama sunucusu üzerinden erişim | Destek hizmetinin verilebilmesi | Lirvena: kendi hesapları, erişim onayı, oturum kaydı (PRC-002). Hastane: kendi ağı, sunucuları ve yedekleri |
| Bulut müşterileri | HBYS web arayüzü (TLS), müşteri kullanıcı yönetimi | Hizmetin tamamı | Lirvena: altyapı, uygulama, yedek. Müşteri: kendi kullanıcılarının yetkilendirilmesi |
| Sağlık Bakanlığı servisleri (e-Nabız/Sağlık.NET) | HBYS'den hastane adına web servis çağrıları | Mevzuat uyumu | Lirvena: entegrasyonun doğruluğu ve servis yapılandırmalarının korunması |
| SGK MEDULA | Provizyon ve fatura web servisleri | Hastanelerin faturalaması | Lirvena: servis kimlik bilgilerinin uygulamada korunması. Hastane: kimlik bilgisinin sahibi |
| Kolokasyon veri merkezi | Fiziksel barındırma, enerji, soğutma, internet | Bulut hizmetinin kullanılabilirliği | Sağlayıcı: bina, enerji, soğutma, çevre güvenliği. Lirvena: kabin içi her şey |
| E-posta ve işbirliği SaaS | Kurumsal e-posta, dosya paylaşımı | İç ve dış iletişim | Sağlayıcı: platform güvenliği. Lirvena: hesaplar, MFA, paylaşım ayarları |
| SMS gönderim sağlayıcısı | HBYS'den randevu hatırlatma SMS'leri (hasta adı ve telefonu) | Müşteri hizmet özelliği | Alt işleyen; sözleşme ve değerlendirme Lirvena'da |
| Mali müşavirlik firması | Bordro ve muhasebe verisi aktarımı | Finans süreçleri | Gizlilik sözleşmesi ve şifreli aktarım |

## Kapsam dışı unsurlar

1. **Müşteri hastanelerin kendi bilgi sistemleri ve HBYS'yi kullanım süreçleri:**
   - **Gerekçe:** Bu sistemler müşterinin mülkiyetinde ve yönetimindedir; veri sorumlusu müşteridir.
   - **Neden BGYS sonucunu zayıflatmaz:** Lirvena'nın bu sistemlere dokunduğu her nokta kapsam içidir (uzaktan erişim, dağıtılan yazılım, veri işleme sözleşmesi).
2. **Lirvena Akademi tanıtım ve eğitim videoları web sitesi:**
   - **Gerekçe:** Site ayrı bir barındırma sağlayıcısında çalışır. Yalnız herkese açık pazarlama içeriği barındırır; kişisel veya hasta verisi tutmaz. Kurumsal ağa, kod deposuna veya üretim ortamına bağlantısı yoktur.
   - **Neden BGYS sonucunu zayıflatmaz:** Sitenin ele geçirilmesi yalnız itibar etkisi doğurur; bu etki DH-09 kapsamında izlenir. Siteye erişen yönetici hesapları kurumsal MFA kuralına tabidir.
3. **Dış kaynaklı yazılım geliştirme:**
   - Lirvena dışarıya yazılım geliştirtmez. Bu, Genel Müdür kararıdır ve kapsamın bir varsayımıdır.
   - Bu nedenle A.8.30 Uygulanabilirlik Bildirgesinde hariç tutulmuştur. Dış kaynak kullanımı gündeme gelirse kapsam ve SoA yeniden değerlendirilir.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 08.09.2026 |
| Gözden geçiren | Leyla Sezer (Hukuk ve KVKK Sorumlusu) | Uygun | 12.09.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay (v1.0), Onay (v1.1) | 15.09.2026, 30.10.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 08.09.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 15.09.2026 | Kapsam onaylandı | Deniz Karaca |
| 1.1 | 30.10.2026 | Uygulanabilirlik Bildirgesi v1.0 ve prosedür kimlikleri bağlandı; kapsam değişmedi | Deniz Karaca |
