# Kişisel Sağlık Verilerinin Korunması Politikası

**Doküman kodu:** LRV-POL-004  
**Yönetim sistemi:** BGYS (KVKK uyum programıyla ortak)  
**Sürüm:** 1.0  
**Politika sahibi:** Hukuk ve KVKK Sorumlusu  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 01.11.2026  
**Gözden geçirme tarihi:** 01.11.2027 veya mevzuat değişikliğinde  
**Üst politika:** POL-001  
**İlgili standart maddeleri:** A.5.12, A.5.13, A.5.33, A.5.34, A.8.10, A.8.11

## Amaç

Lirvena'nın müşteri hastaneler adına işlediği kişisel sağlık verilerinin nasıl sınıflandırılacağını, işleneceğini, aktarılacağını ve imha edileceğini belirler. Politika, Lirvena'nın KVKK kapsamındaki veri işleyen rolünü ve bu rolden doğan sözleşmesel yükümlülükleri uygulamaya döker.

> Bu politika hukuki görüş değildir. Mevzuat yorumu gerektiren konularda Hukuk ve KVKK Sorumlusu karar verir.

## Kapsam

Bu politika şunları kapsar:
- Bulut müşterilerinin üretim veri tabanlarında, yedeklerde, destek oturumlarında ve destek taleplerinde Lirvena personelinin eriştiği tüm hasta verileri
- Lirvena'nın veri sorumlusu olduğu çalışan verileri (sınıflandırma ve imha kuralları bakımından)

## Bilgi sınıflandırma şeması

| Sınıf | Tanım | Örnek | Temel kural |
|---|---|---|---|
| Çok gizli | İfşası hastalara veya Lirvena'ya ağır zarar verir | Hasta verileri, yedekler, kod imzalama anahtarı, sağlık raporu içeren özlük dosyaları | Yalnız kişiye özel ve kayıtlı erişim, şifreli saklama ve aktarım, test ortamında kullanım yasak |
| Gizli | Yalnız yetkili çalışanlar görebilir | Kaynak kod, sözleşmeler, mimari belgeler, destek talepleri | Rol bazlı erişim, dışarıya yalnız şifreli bağlantıyla |
| Kurum içi | Tüm çalışanlar görebilir | Politikalar, duyurular | Dışarıya paylaşım birim müdürü onayıyla |
| Herkese açık | Yayımlanması onaylanmış | Web sitesi içerikleri | Kısıtlama yok |

Belgelerin altbilgisinde sınıf etiketi bulunur (PRC-005). Etiketsiz bir belge "gizli" kabul edilir.

## Politika ilkeleri

- **Veri işleyen olarak çalışmak:** Lirvena hasta verisini yalnız müşteri sözleşmesinde ve veri işleme sözleşmesinde tanımlanan amaçlarla, müşteri talimatıyla işler. Kendi amaçları için kullanmaz. Hiçbir hasta verisini satmaz, analiz için dışarı aktarmaz.
- **Yazılı veri işleme sözleşmesi:** Her müşteriyle standart veri işleme sözleşmesi imzalanır (KAN-006). Sözleşme asgari olarak şunları içerir:
  - işleme amacı
  - teknik ve idari tedbirler
  - ihlalin 24 saat içinde bildirilmesi
  - alt işleyenlerin müşteri onayıyla kullanılması
  - sözleşme sonunda iade ve imha
  - müşterinin denetim hakkı
- **Veri minimizasyonu:** Destek sırasında yalnız sorunu çözmek için gereken kayıtlar açılır. Alt işleyenlere giden veri en aza indirilir; örneğin SMS sağlayıcısına hasta adı yerine baş harfler gönderilir.
- **Test ortamında gerçek veri yok:** Gerçek hasta verisi test, demo ve geliştirme ortamlarına yalnız otomatik maskeleme hattından geçerek aktarılır (A.8.11, RIP-002). Maskelenmemiş veri tespit edilirse olay olarak ele alınır.
- **Yurt içinde saklama:** Hasta verisi, kuruluş kararı olarak yalnız Türkiye'deki veri merkezlerinde saklanır. Yurt dışında barındırılan hizmetler hasta verisi için kullanılmaz.
- **Kişisel veri işleme envanteri:** Lirvena'nın veri işleyen ve veri sorumlusu olarak yürüttüğü işleme faaliyetleri envanterde tutulur (KAN-007) ve yılda bir güncellenir.
- **İhlal bildirimi:** Hasta verisini etkileyen her olay PRC-004'e göre değerlendirilir. İhlal veya ihlal şüphesi tespitten itibaren en geç 24 saat içinde müşteriye yazılı olarak bildirilir. KVKK Kuruluna bildirim kararı veri sorumlusu olan müşteriye aittir; Lirvena bu bildirim için gereken bilgileri sağlar.
- **Saklama ve imha:**
  - Hasta verisi sözleşme süresince saklanır.
  - Sözleşme bitiminde müşteri talimatına göre iade edilir ve imha edilir; imha tutanakla kayıt altına alınır.
  - Destek taleplerine eklenen dosyalar 30 gün sonra otomatik silinir (A.8.10).

## Roller ve sorumluluklar

| Rol | Sorumluluk | Yetki veya karar sınırı |
|---|---|---|
| Hukuk ve KVKK Sorumlusu | Veri işleme sözleşmeleri, envanter, mevzuat takibi, ihlal bildirim koordinasyonu | Mevzuat yorumu ve sözleşme metni |
| BGYS Yöneticisi | Teknik ve idari tedbirlerin işletilmesi ve izlenmesi | |
| Kalite ve Test Lideri | Test ortamında yalnız maskeli veri kullanılması | Maskeleme istisnası veremez |
| Barındırma ve Operasyon Müdürü | Üretim verisinin, yedeklerin ve imhanın yönetimi | |
| Müşteri Destek Müdürü | Destek sırasında veri minimizasyonu ve paylaşım kurallarına uyum | |

## Uyum ve istisnalar

Bu politikanın hasta verisine ilişkin kurallarına istisna verilmez. Sınıflandırma ve etiketleme kurallarındaki istisnalar BGYS Yöneticisinin onayıyla kayda alınır.

## İzleme ve gözden geçirme

| İzlenen | Hedef veya sıklık | Kaynak |
|---|---|---|
| İmzalı veri işleme sözleşmesi oranı | %100 hedef | KAN-006 |
| Test ortamı taraması (HDF-04) | Aylık | KAN-014 |
| 30 günden eski destek eki sayısı | Aylık | KAN-028 |
| Mevzuat değişiklik takibi | Aylık | KAN-027 |

## İlgili dokümanlar ve kayıtlar

- **Politikalar:**
  - POL-002 Erişim Kontrolü Politikası
  - POL-003 Kabul Edilebilir Kullanım ve Bilgi Aktarımı Politikası
- **Prosedürler:**
  - PRC-004 Olay Müdahale Prosedürü
  - PRC-005 Dokümante Edilmiş Bilgi Prosedürü (saklama ve imha tablosu)
- **Kayıtlar:**
  - KAN-006 veri işleme sözleşmesi durum listesi
  - KAN-007 kişisel veri işleme envanteri

## Onay ve değişiklik geçmişi

| Sürüm | Tarih | Değişiklik özeti | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 0.1 | 21.10.2026 | İlk taslak | Leyla Sezer | |
| 1.0 | 01.11.2026 | Sınıflandırma şeması ve 24 saatlik bildirim kuralı eklendi, yayımlandı | Leyla Sezer | Selim Akdağ |
