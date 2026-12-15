# Bilgi Güvenliği Olay Müdahale Prosedürü

**Doküman kodu:** LRV-PRC-004  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 05.11.2026  
**Gözden geçirme tarihi:** 05.11.2027 (her tatbikat ve Kritik/Yüksek olay sonrasında ayrıca)  
**ISO 27001 ilişkisi:** 8.1, A.5.5, A.5.24, A.5.25, A.5.26, A.5.27, A.5.28, A.6.8

## Amaç

Bilgi güvenliği olaylarının bildirilmesini, sınıflandırılmasını, sınırlandırılmasını, giderilmesini, kurtarılmasını ve olaydan ders çıkarılmasını düzenler. Müşteriye 24 saat içinde bildirim (GRK-03) ve Siber Güvenlik Başkanlığına gecikmesiz bildirim (GRK-10) yükümlülüklerinin uygulama adımlarını içerir.

**Tanımlar:**
- **Olay belirtisi (event):** Güvenliği etkileyebilecek her gözlem.
- **Olay (incident):** Gizlilik, bütünlük veya kullanılabilirliği gerçekten etkileyen ya da etkilemesi muhtemel durum.
- **Kişisel veri ihlali:** Hasta veya çalışan verilerinin yetkisiz kişilerce elde edilmesi, değiştirilmesi veya erişilemez hale gelmesi.

## Bildirim kanalları

| Kim | Kanal | Erişilebilirlik |
|---|---|---|
| Çalışanlar | Güvenlik bildirim e-posta adresi, talep sisteminde "Güvenlik" kategorisi veya doğrudan BGYS Yöneticisi / Bilgi Güvenliği Uzmanı | E-posta ve talep sistemi 7/24 izlenir. Mesai dışında destek nöbetçisi Kritik/Yüksek bildirimleri telefonla BGYS Yöneticisine iletir |
| Müşteri hastaneler | Destek portalında güvenlik kategorisi veya destek hattı | 7/24 destek hattı |
| Tedarikçiler | Sözleşmede tanımlı güvenlik bildirim e-posta adresi | 7/24 |
| Otomatik izleme | Alarm kuralları (OPS-001) | Mesai içi 15 dakikada değerlendirme |

Çalışanlar şüpheli durumu **kendileri araştırmaz**, hemen bildirir. Kendiliğinden yapılan bildirim, çalışanın hatasından kaynaklansa bile disiplin değerlendirmesinde lehe sayılır.

## Önceliklendirme

| Seviye | Ölçüt | İlk yanıt süresi | Eskalasyon |
|---|---|---|---|
| Kritik | Birden fazla müşteride hizmet kesintisi, fidye yazılımı, hasta verisinin dışarı sızdığına dair kanıt, imzalı güncelleme paketinin bütünlüğünün bozulması | 30 dakika | Genel Müdür ve olay ekibinin tamamı hemen. Kriz toplantısı 1 saat içinde. İş sürekliliği planı (PLN-001) devreye alınabilir |
| Yüksek | Tek müşteride hizmet kesintisi, hasta verisine yetkisiz erişim şüphesi, ayrıcalıklı hesabın ele geçirilmesi | 1 saat | BGYS Yöneticisi, ilgili müdür, Hukuk ve KVKK Sorumlusu |
| Orta | Ele geçirilen ama kullanılamayan kimlik bilgisi, hasta verisinin kurum içinde yanlış yere kopyalanması, başarılı oltalama tıklaması | 4 saat (iş saati) | BGYS Yöneticisi |
| Düşük | Engellenen zararlı yazılım, politika ihlali niteliğinde küçük olaylar | 1 iş günü | Bilgi Güvenliği Uzmanı |

Kişisel veri içeren her olay en az **Orta** seviyede ele alınır ve Hukuk ve KVKK Sorumlusu bilgilendirilir.

## Olay ekibi

| Rol | Görev |
|---|---|
| Olay yöneticisi: BGYS Yöneticisi (yedeği Bilgi Güvenliği Uzmanı) | Koordinasyon, sınıflandırma ve bildirim kararlarının hazırlanması |
| Teknik müdahale: Barındırma ve Operasyon Müdürü, BT Sistem Sorumlusu | Sınırlandırma, giderme, kurtarma |
| Hukuk ve KVKK Sorumlusu | Kişisel veri ihlali değerlendirmesi, müşteri ve otorite bildirim metinleri |
| Müşteri Destek Müdürü | Etkilenen müşterilerle iletişim |
| Genel Müdür | Kritik olaylarda karar, dış bildirim onayı |

## Müdahale adımları

1. **Kaydetme ve ilk doğrulama:** Bildirim olay kaydına (REG-011) OLY numarasıyla işlenir. Bilgi Güvenliği Uzmanı bildirimin gerçek bir olay olup olmadığını doğrular.
2. **Sınıflandırma ve eskalasyon:** Önceliklendirme tablosuna göre seviye belirlenir; kişisel veri içerip içermediği işaretlenir. Eskalasyon sütunundaki kişiler bilgilendirilir.
3. **Sınırlandırma:** Etkiyi durduracak ilk önlemler alınır. Örnekler:
   - hesabın kilitlenmesi
   - parolanın sıfırlanması
   - cihazın ağdan ayrılması
   - ekin silinmesi
   - etkilenen kiracının izole edilmesi
4. **Kök nedenin giderilmesi:** Zararlı yazılım temizliği, açığın kapatılması veya yanlış yapılandırmanın düzeltilmesi yapılır. Gerekiyorsa acil değişiklik (PRC-001) uygulanır.
5. **Kurtarma ve doğrulama:** Sistemler normale döndürülür. Yedekten dönüş gerekiyorsa PRC-003 ve PLN-001 uygulanır. Normale dönüş, izleme ile en az 48 saat doğrulanır.
6. **Kanıt ve iletişim yönetimi:**
   - **Kanıt koruma:** Kanıtlar (kayıtlar, disk imajları, e-postalar) değiştirilmeden kopyalanır. Kopyanın sağlama değeri alınır ve şifreli kanıt alanına konur (A.5.28).
   - **Kanıt zinciri:** Kim, ne zaman, hangi kanıtı aldı bilgisi olay kaydına yazılır. Kanıt zinciri formu 2027 Q1'de devreye alınacaktır.
   - **İletişim:** Dış iletişim yalnız olay yöneticisi ve Genel Müdür onayıyla yapılır.
7. **Olay sonrası inceleme:** Kritik, Yüksek ve kişisel veri içeren olaylarda kapanıştan sonra 10 iş günü içinde inceleme toplantısı yapılır. Toplantıda kök neden, dersler, risk kaydına etkisi ve gerekiyorsa düzeltici faaliyet kaydedilir (A.5.27).

## Yasal ve sözleşmesel bildirim

Bildirim kararları olay yöneticisi ile Hukuk ve KVKK Sorumlusu tarafından hazırlanır ve Genel Müdür tarafından onaylanır. Karar, gerekçesiyle birlikte olay kaydına yazılır. Bildirim yapılmaması da bir karardır ve gerekçesi kaydedilir.

| Kime | Ne zaman | Kim hazırlar | Not |
|---|---|---|---|
| Etkilenen müşteri hastane (veri sorumlusu) | Hasta verisini etkileyen ihlal veya ihlal şüphesinde tespitten itibaren en geç 24 saat | Hukuk ve KVKK Sorumlusu, Müşteri Destek Müdürü | Veri işleme sözleşmesi gereği (GRK-03). KVKK Kuruluna bildirim kararı müşteriye aittir; Lirvena gerekli bilgileri sağlar |
| Siber Güvenlik Başkanlığı | 7545 sayılı Kanun kapsamında bildirim gerektiren siber olay veya zafiyette gecikmeksizin | BGYS Yöneticisi | Bildirim kapsamı ve biçimi ikincil mevzuata göre izlenir (KAN-027) |
| Kişisel Verileri Koruma Kurulu | Lirvena'nın veri sorumlusu olduğu (çalışan verileri) ihlallerde mevzuattaki süre içinde | Hukuk ve KVKK Sorumlusu | |
| Kritik tedarikçi | Olay tedarikçinin hizmetini etkiliyorsa veya tedarikçiden kaynaklanıyorsa | Barındırma ve Operasyon Müdürü | Sözleşmedeki bildirim maddesi |
| Kolluk ve adli makamlar | Suç şüphesinde | Hukuk ve KVKK Sorumlusu | Genel Müdür onayıyla |

İletişim bilgileri (otorite kanalları, müşteri veri sorumlusu irtibatları, tedarikçi güvenlik adresleri) olay ekibinin erişebildiği iletişim listesinde tutulur ve üç ayda bir doğrulanır (A.5.5). Bu teslim paketine gerçek iletişim bilgileri konmamıştır.

## Tatbikat

Yılda en az bir masa başı tatbikat yapılır. İlk tatbikat 19.11.2026'da fidye yazılımı senaryosuyla yapılmıştır (KAN-008). Tatbikat bulguları bu prosedürün sonraki sürümüne girdi olur.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 27.10.2026 |
| Gözden geçiren | Leyla Sezer (Hukuk ve KVKK Sorumlusu) | Uygun | 02.11.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 05.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 27.10.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 05.11.2026 | Müşteri 24 saat ve Siber Güvenlik Başkanlığı bildirim adımları eklendi, onaylandı | Deniz Karaca |
