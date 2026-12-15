# Erişim Kontrolü Politikası

**Doküman kodu:** LRV-POL-002  
**Yönetim sistemi:** BGYS  
**Sürüm:** 1.0  
**Politika sahibi:** BT Sistem Sorumlusu  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 01.11.2026  
**Gözden geçirme tarihi:** 01.11.2027  
**Üst politika:** POL-001  
**İlgili standart maddeleri:** A.5.15, A.5.16, A.5.17, A.5.18, A.8.2, A.8.3, A.8.5, A.8.18

## Amaç

Lirvena'nın sistemlerine ve müşteri hastanelerin hasta verilerine kimin, hangi yetkiyle ve nasıl erişeceğine ilişkin kuralları belirler. Bu politika en çok şu riskleri azaltmak için yazılmıştır:
- RSK-001: ortak destek hesabıyla yetkisiz erişim
- RSK-007: ayrılan personelin açık kalan hesapları
- RSK-019: İK klasörüne gereğinden geniş erişim

## Kapsam

Tüm çalışanları, stajyerleri ve geçici olarak erişim verilen tedarikçi personelini kapsar. Şu sistemlere uygulanır:
- dizin hizmeti
- VPN ve PAM
- kod deposu ve derleme hattı
- barındırma yönetim panelleri
- destek talep sistemi
- kurumsal e-posta ve işbirliği platformu
- dosya paylaşım alanları
- Lirvena HBYS'nin bulut ortamındaki yönetici hesapları

Müşteri hastanelerin kendi HBYS kullanıcılarının yetkilendirilmesi müşterinin sorumluluğundadır. Lirvena bu amaçla ürüne rol bazlı yetkilendirme özelliği sağlar (A.8.3).

## Politika ilkeleri

- **Kişiye özel hesap:** Her kullanıcının kendine ait bir hesabı olur. Ortak veya paylaşılan kullanıcı hesabı açılmaz. Servis hesapları yalnız sistemler arası iletişim için açılır, her birinin sorumlu bir sahibi vardır ve etkileşimli oturum açmada kullanılamaz.
- **İş gereği kadar yetki:** Yetkiler rol-yetki matrisindeki (KAN-001) rol tanımlarına göre verilir. Matris dışındaki her yetki, varlık sahibinin yazılı onayını ve bir bitiş tarihini gerektirir.
- **Çok etkenli kimlik doğrulama:** VPN, PAM, kod deposu, e-posta, barındırma yönetim panelleri ve uzaktan erişilen her sistemde MFA zorunludur. MFA'sız erişim için istisna verilmez.
- **Ayrıcalıklı erişim:**
  - Yönetici yetkileri ayrı bir yönetici hesabıyla kullanılır; günlük işler normal hesapla yapılır.
  - Müşteri sunucularına ve üretim veri tabanlarına ayrıcalıklı erişim yalnız PAM üzerinden, zaman sınırlı ve kayıt altında yapılır (PRC-002).
  - Ayrıcalıklı hesap envanteri tutulur.
- **Kimlik doğrulama bilgileri:**
  - Parolalar en az 14 karakterdir ve kurumsal parola kasasında saklanır.
  - Parolalar yazılı olarak, e-postayla veya sohbet uygulamasıyla paylaşılmaz.
  - Servis kimlik bilgileri (ör. Bakanlık ve SGK servis tanımları) yalnız uygulamanın şifreli yapılandırma alanında tutulur.
- **Erişim hakları yaşam döngüsü:**
  - İşe girişte hesap, İK talebi ve varlık sahibi onayıyla açılır.
  - Görev değişikliğinde eski yetkiler en geç 5 iş günü içinde kaldırılır.
  - Ayrılışta tüm hesaplar son iş günü kapatılır (PRC-006, WFL-002).
- **Düzenli gözden geçirme:** Ayrıcalıklı hesaplar ve kritik sistem erişimleri üç ayda bir, diğer erişimler yılda bir varlık sahiplerince gözden geçirilir. Sonuç tutanakla kaydedilir (KAN-002).
- **Yasal ve sözleşmesel uyum:** Hasta verisine erişim, müşteri sözleşmeleri ve veri işleme sözleşmeleri (GRK-01, GRK-04) ile sınırlıdır. Erişimler, müşterinin talep ettiğinde gösterilebilecek biçimde kayıt altında tutulur.

## Roller ve sorumluluklar

| Rol | Sorumluluk | Yetki veya karar sınırı |
|---|---|---|
| BT Sistem Sorumlusu | Hesapları açar ve kapatır, MFA ve PAM'i yönetir, ayrıcalıklı hesap envanterini tutar | Matris dışındaki yetkiyi tek başına veremez |
| Varlık sahipleri | Kendi sistemlerine erişim taleplerini onaylar, üç aylık gözden geçirmeyi yapar | Kendi sistemi için matris dışı yetkiyi en çok 90 gün süreyle onaylayabilir |
| İK ve İdari İşler Müdürü | İşe giriş, görev değişikliği ve ayrılışları zamanında bildirir | |
| BGYS Yöneticisi | Politikaya uyumu izler, istisnaları kaydeder | Orta düzey riskli istisnaları onaylar |
| Kullanıcılar | Hesaplarını ve MFA araçlarını kimseyle paylaşmaz | |

## Uyum ve istisnalar

- **İstisna talebi:** Politikadan sapma gerektiren durumlar BGYS Yöneticisine yazılı olarak bildirilir. İstisnalar en çok 90 gün için verilir ve istisna kaydına yazılır.
- **Onaylanamayan istisnalar:** MFA ve ortak hesap yasağı için istisna verilmez.
- **İhlal:** İhlaller olay olarak kaydedilir (PRC-004) ve disiplin sürecine (PRC-006) konu olabilir.

## İzleme ve gözden geçirme

| Ölçüt | Hedef | Kaynak |
|---|---|---|
| KPI-03 Ayrıcalıklı hesap gözden geçirme oranı | %100 | Üç aylık gözden geçirme |
| KPI-05 Ayrılan personel hesaplarının son iş günü kapatılma oranı | %100 | Ayrılış kayıtları |
| HDF-01 PAM üzerinden yapılan uzaktan destek oturumu oranı | %100 | PAM kayıtları |

Politika yılda bir kez veya erişimle ilgili önemli bir olayda gözden geçirilir.

## İlgili dokümanlar ve kayıtlar

- **Prosedürler:**
  - PRC-002 Uzaktan Destek Erişim Prosedürü
  - PRC-006 Personel Giriş, Görev Değişikliği ve Ayrılış Prosedürü
- **İş akışları:**
  - WFL-001 Uzaktan Destek Erişim Talebi
  - WFL-002 Ayrılış Hesap Kapatma
- **Kayıtlar:**
  - KAN-001 rol-yetki matrisi
  - KAN-002 erişim gözden geçirme tutanağı
  - KAN-003 ayrıcalıklı hesap envanteri

## Onay ve değişiklik geçmişi

| Sürüm | Tarih | Değişiklik özeti | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 0.1 | 20.10.2026 | İlk taslak | Kaan Öztürk | |
| 1.0 | 01.11.2026 | Risk işleme planı (RIP-001, RIP-007, RIP-019) gereklilikleri eklendi, yayımlandı | Kaan Öztürk | Selim Akdağ |
