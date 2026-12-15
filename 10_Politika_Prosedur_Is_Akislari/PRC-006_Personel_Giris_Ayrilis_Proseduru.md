# Personel Giriş, Görev Değişikliği ve Ayrılış Prosedürü

**Doküman kodu:** LRV-PRC-006  
**Yönetim sistemi:** Entegre (BGYS ve İK)  
**Sürüm:** 1.1  
**Süreç sahibi:** İK ve İdari İşler Müdürü  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 07.12.2026  
**Gözden geçirme tarihi:** 01.11.2027  
**Üst politika:** POL-001, POL-002  
**İlgili standart maddeleri:** A.5.11, A.5.18, A.6.1, A.6.2, A.6.3, A.6.4, A.6.5, A.6.6

## Amaç ve kapsam

Bir çalışanın işe alımından ayrılışına kadar bilgi güvenliğiyle ilgili adımları belirler:
- tarama
- sözleşme ve gizlilik taahhüdü
- eğitim
- hesap açma
- yetki güncelleme
- hesap kapatma
- varlık iadesi
- disiplin

Bağlı riskler: RSK-007 (ayrılan personel hesapları), RSK-005 (destek personelinin veri paylaşımı), RSK-019 (görev değiştiren çalışanların eski yetkileri).

Kapsam tüm çalışanlar, stajyerler ve 1 aydan uzun süre Lirvena sistemlerine erişen yüklenici personelidir.

## Tanımlar ve girdiler

| Terim veya girdi | Açıklama | Kaynak |
|---|---|---|
| İşe giriş kontrol listesi | Sözleşme, taahhütname, politika onayı, eğitim ve hesap açma adımları | İK sistemi |
| Ayrılış bildirimi | İK'nın ayrılış tarihini BT'ye ve birim müdürüne bildirmesi | WFL-002 |
| Rol-yetki matrisi | Hangi rolün hangi sistemlere erişeceği | KAN-001 |

## Roller

| Rol | Sorumluluk | RACI değeri |
|---|---|---|
| İK ve İdari İşler Müdürü | Sürecin sahibi; tarama, sözleşme, bildirimler | A |
| Birim müdürü | Rol ve yetki talebi, ayrılışta iş devri | R |
| BT Sistem Sorumlusu | Hesap açma, değiştirme, kapatma; cihaz teslim alma | R |
| BGYS Yöneticisi | İşe giriş eğitimi, disiplin sürecine bilgi güvenliği girdisi | C |

## Prosedür adımları

### İşe giriş

| No | Sorumlu | Girdi veya tetikleyici | Yapılacak işlem | Kontrol veya karar ölçütü | Çıktı | Kanıt veya kayıt |
|---|---|---|---|---|---|---|
| 1 | İK | Aday seçildi | Referans ve diploma doğrulaması yap; hasta verisine erişecek rollerde önceki iş yeri referansı zorunlu | Doğrulama olumlu | Tarama kaydı | İK dosyası |
| 2 | İK | Teklif kabul edildi | İş sözleşmesini (bilgi güvenliği maddesi dahil) ve gizlilik taahhütnamesini imzalat | İkisi de imzalı değilse hesap açılmaz | İmzalı belgeler | KAN-011 |
| 3 | Birim müdürü ve BT | İşe başlama tarihi | Rol-yetki matrisine göre hesapları aç, MFA kaydını yaptır | Matris dışı yetki yok | Hesaplar | Talep kaydı |
| 4 | BGYS Yöneticisi | İlk iş haftası | Politika onayı ve bilgi güvenliği giriş eğitimi | Eğitim sınavı 70 puan veya üstü | Eğitim kaydı | REG-012 |

### Görev değişikliği

| No | Sorumlu | Girdi veya tetikleyici | Yapılacak işlem | Kontrol veya karar ölçütü | Çıktı | Kanıt veya kayıt |
|---|---|---|---|---|---|---|
| 5 | İK | Görev değişikliği kararı | Talep sisteminde “Görev değişikliği” formunu doldur. Sistem BT'ye son tarihli görev ve eski/yeni birim müdürlerine bilgi görevi açar | Form değişiklik tarihinden önce | Talep kaydı | Talep kaydı |
| 6 | BT | Bildirim | Yeni rol yetkilerini ver, eski rol yetkilerini en geç 5 iş günü içinde kaldır | Eski yetki kalmadı | Güncel yetkiler | Talep kaydı |

### Ayrılış

| No | Sorumlu | Girdi veya tetikleyici | Yapılacak işlem | Kontrol veya karar ölçütü | Çıktı | Kanıt veya kayıt |
|---|---|---|---|---|---|---|
| 7 | İK | İstifa veya fesih | Talep sisteminde ayrılış formunu doldurarak WFL-002 v1.1 iş akışını başlat | Son iş günü belli | Ayrılış formu ve BT görevi | Talep sistemi |
| 8 | BT | Ayrılış formu | Son iş günü mesai bitiminde tüm hesapları kapat (WFL-002) | Kontrol listesindeki tüm sistemler kapalı | Kapalı hesaplar | KAN-023 |
| 9 | İK ve BT | Son iş günü | Dizüstü, kart, MFA aracı ve belgeleri teslim al; gizlilik yükümlülüğünün sürdüğünü yazılı hatırlat | İade tutanağı imzalı | İade tutanağı | KAN-023 |

## İstisna ve eskalasyon

- **Ani fesih:** Fesih anında hesaplar derhal kapatılır; çalışana fesih bildirimi hesaplar kapatıldıktan sonra yapılır.
- **Disiplin süreci:** Bilgi güvenliği ihlallerinde İK disiplin yönetmeliği uygulanır. Sürece BGYS Yöneticisinin olay değerlendirmesi girdi olur. İhlalin kasıtlı olup olmadığı, etkisi ve çalışanın kendiliğinden bildirim yapıp yapmadığı dikkate alınır.
- **Görev ayrılığı:** Hesap kapatmayı yapan BT personeli kendi hesabıyla ilgili işlemi yapamaz.

## Performans ölçütleri

| Ölçüt | Hesaplama veya değerlendirme yöntemi | Hedef | Sıklık | Sorumlu |
|---|---|---|---|---|
| KPI-05 Ayrılış hesap kapatma | Son iş günü tüm hesapları kapatılan ayrılış / toplam ayrılış | %100 | Aylık | BT Sistem Sorumlusu |
| İlk hafta eğitim tamamlama | İlk iş haftasında eğitimi tamamlayan yeni çalışan oranı | %100 | Aylık | İK ve İdari İşler Müdürü |

## İlgili dokümanlar ve kayıt saklama

| Doküman veya kayıt | Kod | Saklama süresi | Saklama yeri | Erişim yetkisi |
|---|---|---|---|---|
| Ayrılış iş akışı | WFL-002 | Güncel sürüm | 10_Politika_Prosedur_Is_Akislari | İK, BT |
| Gizlilik taahhütnameleri | KAN-011 | Ayrılıştan sonra 10 yıl | İK arşivi (kilitli) | İK |
| Ayrılış ve iade tutanakları | KAN-023 | Ayrılıştan sonra 10 yıl | İK sistemi | İK, BT |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik özeti | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 0.1 | 15.10.2026 | İlk taslak | Zeynep Koral | |
| 1.0 | 01.11.2026 | WFL-002 ayrılış iş akışı bağlandı (RIP-007), yayımlandı | Zeynep Koral | Selim Akdağ |
| 1.1 | 07.12.2026 | Ayrılış ve görev değişikliği bildirimleri ortak e-posta kutusundan talep sistemi görevlerine taşındı (DUF-001) | Zeynep Koral | Selim Akdağ |
