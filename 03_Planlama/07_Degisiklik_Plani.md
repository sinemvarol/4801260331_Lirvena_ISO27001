# BGYS Değişiklik Planı

**Doküman kodu:** LRV-DOC-005  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 30.10.2026  
**Gözden geçirme tarihi:** 31.03.2027 (değişiklik tamamlandığında kapatılır)  
**ISO 27001 ilişkisi:** 6.3

## Amaç

BGYS'de yapılacak önemli değişikliklerin amacını, etkisini, kaynaklarını ve bütünlüğünü planlı biçimde yönetir. Bu kayıt, risk değerlendirmesi sonucunda kararlaştırılan en büyük BGYS değişikliğini (uzaktan destek modelinin yeniden tasarımı) planlar.

## Değişiklik talebi

- **Değişiklik ID:** DEG-001
- **Talep eden:** Murat Yener (Müşteri Destek Müdürü) ve Deniz Karaca (BGYS Yöneticisi)
- **Amaç:** Uzaktan destek modelini ekipçe ortak kullanılan VPN hesabından şu modele geçirmek:
  - kişiye özel hesap ve MFA
  - müşteri onaylı, zaman sınırlı erişim
  - oturumu kaydedilen ayrıcalıklı erişim yönetimi (PAM)
- **Gerekçe:**
  - RSK-001, risk kaydındaki tek **Kritik** risktir (20 puan) ve metodolojiye göre kabul edilemez.
  - Müşteri sözleşmeleri (GRK-04) hastane sistemlerine erişen kişinin bilinmesini ve kaydını gerektirir.
  - Değişiklik roller, prosedürler, müşteri iletişimi ve teknik altyapıyı birlikte etkilediği için Madde 6.3 kapsamında planlı yürütülür.

## Etki değerlendirmesi

| Etki alanı | Etki | Risk | Gerekli eylem |
|---|---|---|---|
| Kapsam | Değişmez. Uzaktan destek zaten kapsam içi | Yok | Kapsam belgesindeki arayüz tablosu PRC-002 referansıyla güncellendi (DOC-002 v1.1) |
| Roller | Destek çalışanlarına bireysel hesap sorumluluğu gelir. Müşteri tarafında erişim onaylayıcı rolü tanımlanır. BT'ye PAM yöneticisi rolü eklenir | Müşteri onayının gecikmesi destek süresini uzatabilir | RACI (REG-006) güncellendi. Müşterilerden onaylayıcı kişi bilgisi alınır. Acil durumlar için önceden onaylı 2 saatlik pencere tanımlanır |
| Dokümanlar | Yeni: PRC-002 Uzaktan Destek Erişim Prosedürü, WFL-001 iş akışı. Güncellenecek: POL-002 Erişim Kontrolü Politikası, müşteri destek sözleşmesi eki | Eski talimatların kullanılmaya devam etmesi | Eski "ortak hesap kullanım talimatı" geri çekilir ve arşivlenir (PRC-005) |
| Kontroller | A.8.2, A.8.5, A.5.15, A.5.16, A.8.18 durumu "Kısmen"den "Uygulandı"ya geçecek. A.8.15 oturum kayıtlarıyla güçlenir | PAM arızasında destek verilememesi (kullanılabilirlik) | PAM için yedekli kurulum ve acil erişim (break-glass) prosedürü |
| Kaynaklar | PAM lisansı (yıllık), 1 sistem uzmanının 3 ay zamanı, destek ekibine 1 saatlik eğitim | Bütçe onayı | Genel Müdür bütçeyi 30.10.2026'da onayladı |
| Müşteriler | 17 yerinde kurulumlu müşterinin VPN yapılandırması değişir | Geçiş sırasında bağlantı kesintisi | Her müşteri için planlı geçiş penceresi ve eski hesabın geçiş sonrası aynı gün kapatılması |

## Uygulama ve geri dönüş

| Adım | Faaliyet | Sorumlu | Tarih |
|---|---|---|---|
| 1 | PAM kurulumu ve MFA entegrasyonu | BT Sistem Sorumlusu | 01.11 – 20.11.2026 |
| 2 | PRC-002 ve WFL-001'in yayımlanması, destek ekibi eğitimi | Müşteri Destek Müdürü | 25.11.2026 |
| 3 | Pilot: 3 müşteri. Başarı ölçütü: 2 hafta boyunca tüm oturumlar PAM'de kayıtlı ve destek süresinde %10'dan fazla artış yok | Müşteri Destek Müdürü | 26.11 – 10.12.2026 |
| 4 | Kademeli geçiş: kalan 14 müşteri, haftada 2–3 müşteri | Müşteri Destek Müdürü | 11.12.2026 – 20.03.2027 |
| 5 | Ortak hesapların tamamen kapatılması ve doğrulama taraması | BT Sistem Sorumlusu | 31.03.2027 |
| 6 | Etkinlik kontrolü: A.8.2 kontrol testi ve RSK-001'in yeniden puanlanması | BGYS Yöneticisi | Nisan 2027 |

- **Test:** Her müşteri geçişinden sonra bir test oturumu açılır. Oturum kaydının PAM'de oluştuğu ve eski ortak hesabın reddedildiği doğrulanır.
- **İletişim:** Her müşteriye geçişten 1 hafta önce yazılı bilgilendirme yapılır, müşteri onaylayıcısı belirlenir. Destek ekibine haftalık kısa toplantıyla duyurulur. İletişim planı 04_Destek/03_Iletisim_Plani.csv dosyasındadır.
- **Geri dönüş koşulları:**
  - Bir müşteride PAM üzerinden 4 saatten uzun süre bağlantı kurulamazsa, o müşteri için acil erişim hesabı kullanılır. Bu hesabın parolası mühürlü zarfta ve kasada tutulur; kullanımı BGYS Yöneticisi onayıyla olur ve olay olarak kaydedilir.
  - Ortak hesaba geri dönülmez.
  - Pilotta başarı ölçütü sağlanmazsa kademeli geçiş durdurulur. Kök neden giderilene kadar pilot uzatılır ve yeni takvim Genel Müdüre sunulur.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 27.10.2026 |
| Gözden geçiren | Murat Yener (Müşteri Destek Müdürü) | Uygun | 29.10.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 30.10.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 27.10.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 30.10.2026 | Bütçe onayıyla yayımlandı | Deniz Karaca |
