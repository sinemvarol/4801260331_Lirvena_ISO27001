# Uzaktan Destek Erişim Prosedürü

**Doküman kodu:** LRV-PRC-002  
**Yönetim sistemi:** BGYS  
**Sürüm:** 1.0  
**Süreç sahibi:** Müşteri Destek Müdürü  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 25.11.2026  
**Gözden geçirme tarihi:** 25.11.2027 (DEG-001 tamamlandığında ayrıca)  
**Üst politika:** POL-002  
**İlgili standart maddeleri:** A.5.15, A.5.16, A.8.2, A.8.5, A.8.15, A.8.18

## Amaç ve kapsam

Destek personelinin yerinde kurulumlu müşteri hastanelerin sunucularına erişimini şu kurallarla düzenler:
- kişiye özel hesap
- müşteri onayı
- zaman sınırlı yetki
- kayıtlı oturum

Bu prosedür, ortak hesapla yapılan eski uzaktan destek yönteminin yerini alır (DEG-001, RSK-001).

- **Kapsam:** Uzaktan destek talebinin gelmesinden oturumun kapanmasına ve kayıtların incelenmesine kadar olan süreç.
- **Geçiş dönemi:** Pilot 26.11–10.12.2026 arasında 3 müşteride yürütülür. Kalan müşteriler DEG-001 takvimine göre 20.03.2027'ye kadar geçer. Geçişi tamamlanmamış müşterilerde eski yöntem yalnız kişiye özel VPN hesabı ve MFA ile kullanılabilir.

## Tanımlar ve girdiler

| Terim veya girdi | Açıklama | Kaynak |
|---|---|---|
| PAM | Ayrıcalıklı erişim yönetimi aracı; müşteri sunucusuna bağlantıyı aracılık ederek açar ve kaydeder | VAR-005 |
| Erişim penceresi | Onaylı erişimin geçerli olduğu süre; en çok 8 saat | Bu prosedür |
| Müşteri onaylayıcısı | Müşteri hastanenin erişimi onaylamaya yetkili bilgi işlem sorumlusu | Müşteri destek sözleşmesi eki |
| Önceden onaylı acil pencere | Müşterinin acil arızalar için önceden onay verdiği 2 saatlik pencere | Müşteri destek sözleşmesi eki |
| Acil erişim hesabı | PAM erişilemez olduğunda kullanılan, parolası mühürlü zarfta saklanan hesap | DEG-001 |

## Roller

| Rol | Sorumluluk | RACI değeri |
|---|---|---|
| Müşteri Destek Müdürü | Sürecin sahibi, haftalık oturum kaydı incelemesi | A |
| Destek uzmanı | Talep açma, oturumu yürütme, işlem notu yazma | R |
| Müşteri onaylayıcısı | Erişimi onaylama veya reddetme | R |
| BT Sistem Sorumlusu | PAM, MFA ve hesap yönetimi | R |
| BGYS Yöneticisi | Acil erişim hesabının kullanımını onaylama | C |

## Prosedür adımları

| No | Sorumlu | Girdi veya tetikleyici | Yapılacak işlem | Kontrol veya karar ölçütü | Çıktı | Kanıt veya kayıt |
|---|---|---|---|---|---|---|
| 1 | Destek uzmanı | Müşteri destek talebi | Talepte uzaktan erişim gerekip gerekmediğini değerlendir | Sorun uzaktan erişimsiz çözülebiliyorsa erişim istenmez | Erişim talebi | Talep kaydı |
| 2 | Destek uzmanı | Erişim talebi | PAM'de talep no, müşteri, hedef sunucu, gerekçe ve süre (en çok 8 saat) ile erişim isteği aç | Zorunlu alanlar dolu | PAM isteği | PAM kaydı |
| 3 | Müşteri onaylayıcısı | PAM isteği | Talebi onayla veya reddet | Onay yoksa erişim açılmaz (acil pencere hariç) | Onay | PAM onay kaydı |
| 4 | Destek uzmanı | Onay | Kişiye özel hesap ve MFA ile PAM'e giriş yap, oturumu PAM üzerinden aç | MFA başarılı | Kayıtlı oturum | PAM oturum kaydı (KAN-003) |
| 5 | Destek uzmanı | Açık oturum | Yalnız talebin gerektirdiği işlemleri yap; hasta verisini görüntülemek gerekiyorsa en az kayıtla sınırla, ekran görüntüsü almadan önce maskele | POL-003 kuralları | İşlem | Oturum kaydı |
| 6 | Destek uzmanı | İş bitti | Oturumu kapat, talebe işlem notu yaz | Pencere bitiminde PAM oturumu otomatik kapatır | Kapalı talep | Talep kaydı |
| 7 | Müşteri Destek Müdürü | Haftalık | Rastgele 10 oturum kaydını incele: talep-oturum eşleşmesi, süre, yapılan işlemler | Uyumsuzluk varsa olay kaydı aç | İnceleme notu | Haftalık inceleme kaydı |

## İstisna ve eskalasyon

- **Acil arıza:** Müşterinin hasta hizmeti durduysa (ör. acil serviste kayıt açılamıyor), önceden onaylı 2 saatlik acil pencere kullanılabilir. Müşteri onaylayıcısı aynı gün içinde geriye dönük olarak bilgilendirilir.
- **PAM'e erişilemiyor:**
  - BGYS Yöneticisinin onayıyla acil erişim hesabı kullanılır.
  - Parola kullanım sonrası değiştirilir ve zarf yeniden mühürlenir.
  - Kullanım olay olarak kaydedilir (PRC-004).
- **Görev ayrılığı:** Destek uzmanı kendi erişim isteğini onaylayamaz. Onay yalnız müşteri tarafından verilir.
- **Ortak hesap yasağı:** Ortak hesap kullanımı tespit edilirse olay kaydı açılır ve ilgili hesap derhal kapatılır.

## Performans ölçütleri

| Ölçüt | Hesaplama veya değerlendirme yöntemi | Hedef | Sıklık | Sorumlu |
|---|---|---|---|---|
| HDF-01 PAM oturum oranı | PAM'de kayıtlı oturum / toplam uzaktan destek oturumu | %100 (31.03.2027) | Aylık | Müşteri Destek Müdürü |
| Onaysız erişim | Müşteri onayı veya acil pencere dışındaki oturum sayısı | 0 | Haftalık | Müşteri Destek Müdürü |
| Acil erişim hesabı kullanımı | Kullanım sayısı | Yılda 2 veya altı | Üç aylık | BGYS Yöneticisi |

## İlgili dokümanlar ve kayıt saklama

| Doküman veya kayıt | Kod | Saklama süresi | Saklama yeri | Erişim yetkisi |
|---|---|---|---|---|
| Uzaktan destek iş akışı | WFL-001 | Güncel sürüm | 10_Politika_Prosedur_Is_Akislari | Tüm destek ekibi |
| PAM oturum kayıtları ve video kayıtları | KAN-003 | 1 yıl | PAM sunucusu (şifreli) | Müşteri Destek Müdürü, BGYS |
| Haftalık oturum inceleme kaydı | | 2 yıl | Talep sistemi | Müşteri Destek Müdürü |
| Müşteri onaylayıcı listesi | | Sözleşme süresince | Belge yönetim sistemi | Destek ekibi |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik özeti | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 0.1 | 12.11.2026 | İlk taslak | Murat Yener | |
| 1.0 | 25.11.2026 | DEG-001 pilotu öncesi yayımlandı, eski ortak hesap talimatı geri çekildi | Murat Yener | Selim Akdağ |
