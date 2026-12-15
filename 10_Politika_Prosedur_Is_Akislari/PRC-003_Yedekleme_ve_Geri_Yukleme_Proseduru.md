# Yedekleme ve Geri Yükleme Prosedürü

**Doküman kodu:** LRV-PRC-003  
**Yönetim sistemi:** BGYS  
**Sürüm:** 1.0  
**Süreç sahibi:** Barındırma ve Operasyon Müdürü  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 01.11.2026  
**Gözden geçirme tarihi:** 01.11.2027 (değiştirilemez yedek devreye alındığında ayrıca)  
**Üst politika:** POL-001  
**İlgili standart maddeleri:** A.8.13, A.8.14, A.5.30

## Amaç ve kapsam

Bulut müşterilerinin HBYS verilerinin ve Lirvena'nın kritik sistemlerinin düzenli yedeklenmesini ve yedeklerin gerçekten geri yüklenebildiğinin aylık testlerle kanıtlanmasını sağlar. Sözleşmedeki RTO 4 saat ve RPO 1 saat taahhütlerinin (GRK-02) teknik dayanağıdır.

- **Bağlı riskler:** RSK-004 (fidye yazılımı), RSK-015 (test edilmemiş yedekler).
- **Kapsam:** VAR-002 üretim veri tabanları, VAR-001 kaynak kod, VAR-005 uzaktan destek yapılandırması, VAR-006 talep sistemi, VAR-008 dizin hizmeti.

## Tanımlar ve girdiler

| Terim veya girdi | Açıklama | Kaynak |
|---|---|---|
| RTO | Hizmetin yeniden çalışır hale gelmesi için azami süre: 4 saat | Bulut hizmet sözleşmesi |
| RPO | Kabul edilebilir azami veri kaybı: 1 saat | Bulut hizmet sözleşmesi |
| Değiştirilemez kopya | Belirlenen süre boyunca silinemeyen ve değiştirilemeyen, ayrı kimlik alanındaki yedek kopyası | RIP-004 (Ocak 2027) |
| Geri yükleme testi | Rastgele seçilen bir yedeğin izole ortama geri yüklenip bütünlüğünün doğrulanması | Bu prosedür |

## Yedekleme takvimi

| Varlık | Yöntem | Sıklık | Saklama | Konum |
|---|---|---|---|---|
| VAR-002 üretim veri tabanları | İşlem günlüğü yedeği | 15 dakikada bir | 35 gün | İstanbul DC yedek depolama |
| VAR-002 üretim veri tabanları | Tam yedek | Günlük 02:00 | 35 gün, ayrıca aylık arşiv 12 ay | İstanbul DC + Ankara FKM kopyası |
| VAR-002 değiştirilemez kopya | Tam yedek | Günlük | 14 gün kilitli | Ayrı kimlik alanı (Ocak 2027'den itibaren) |
| VAR-001 kaynak kod | Depo yedeği | Günlük | 30 gün | İstanbul DC + FKM haftalık |
| VAR-005, VAR-006, VAR-008 | Yapılandırma ve veri yedeği | Günlük | 30 gün | İstanbul DC |

Tüm yedekler şifrelenir. Şifreleme anahtarları yedek sisteminden ayrı tutulur.

## Roller

| Rol | Sorumluluk | RACI değeri |
|---|---|---|
| Barındırma ve Operasyon Müdürü | Sürecin sahibi, test sonuçlarını onaylar | A |
| Sistem uzmanı | Yedek işlerini izler, geri yükleme testini yapar | R |
| Kalite ve Test Lideri | Test edilen veri tabanında uygulama düzeyinde doğrulama yapar | C |
| BGYS Yöneticisi | Başarısız testleri olay veya düzeltici faaliyet olarak değerlendirir | I |

## Prosedür adımları

| No | Sorumlu | Girdi veya tetikleyici | Yapılacak işlem | Kontrol veya karar ölçütü | Çıktı | Kanıt veya kayıt |
|---|---|---|---|---|---|---|
| 1 | Sistem uzmanı | Her iş günü 09:00 | Önceki gecenin yedek iş raporunu kontrol et | Başarısız iş varsa aynı gün yeniden çalıştır ve kayda al | Günlük kontrol notu | Yedek yazılımı raporu |
| 2 | Barındırma ve Operasyon Müdürü | Her ayın ilk haftası | Geri yükleme testi için bir bulut müşterisi ve bir yedek tarihi rastgele seç | Aynı müşteri art arda iki ay seçilmez | Test planı | KAN-015 |
| 3 | Sistem uzmanı | Test planı | Yedeği izole test ağına geri yükle; başlangıç ve bitiş saatini kaydet | Geri yükleme süresi 4 saat veya altı | Geri yüklenmiş veri tabanı | KAN-015 |
| 4 | Sistem uzmanı ve Kalite ve Test Lideri | Geri yüklenmiş veri tabanı | Bütünlüğü doğrula: tablo sayısı, kayıt sayısı karşılaştırması, sağlama değeri, uygulama açılış testi | Fark yok, uygulama açılıyor | Doğrulama sonucu | KAN-015 |
| 5 | Sistem uzmanı | Doğrulama bitti | İzole ortamdaki geri yüklenmiş veriyi sil | Silme kaydı var | Temiz ortam | KAN-015 |
| 6 | Barındırma ve Operasyon Müdürü | Test sonucu | Sonucu onayla, KPI-04'e işle | Başarısızsa adım 7 | Onaylı test kaydı | KAN-015 |
| 7 | BGYS Yöneticisi | Başarısız veya RTO aşan test | Olay kaydı ve gerekirse düzeltici faaliyet aç | | DUF kaydı | 07_Iyilestirme |

## İstisna ve eskalasyon

- **Ardışık başarısız yedek işi:** Bir veri tabanının yedeği 2 gün üst üste başarısız olursa durum Barındırma ve Operasyon Müdürüne ve BGYS Yöneticisine iletilir, müşteri RPO riski açısından değerlendirilir.
- **Gerçek veri ile test:** Geri yükleme testinde gerçek hasta verisi kullanılır; bu nedenle test yalnız üretimle aynı güvenlik düzeyindeki izole ağda yapılır ve test sonunda veri silinir. Test ortamına (VAR-004) geri yükleme yapılmaz.

## Performans ölçütleri

| Ölçüt | Hesaplama veya değerlendirme yöntemi | Hedef | Sıklık | Sorumlu |
|---|---|---|---|---|
| KPI-04 Geri yükleme testi başarı oranı | 4 saat içinde ve bütünlük doğrulamasıyla başarılı test / toplam test | %100 | Aylık | Barındırma ve Operasyon Müdürü |
| Yedek işi başarı oranı | Başarılı iş / toplam iş (30 gün) | %99 veya üstü | Aylık | Sistem uzmanı |

## İlgili dokümanlar ve kayıt saklama

| Doküman veya kayıt | Kod | Saklama süresi | Saklama yeri | Erişim yetkisi |
|---|---|---|---|---|
| Geri yükleme test kayıtları | KAN-015 | 3 yıl | Belge yönetim sistemi | Barındırma, BGYS |
| Değiştirilemez yedek yapılandırması | KAN-016 | Güncel sürüm | Yedek sistemi | Barındırma |
| İş sürekliliği ve felaket kurtarma planı | PLN-001 | Güncel sürüm | 05_Isletim | Yöneticiler |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik özeti | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 0.1 | 24.10.2026 | İlk taslak | Ece Tunalı | |
| 1.0 | 01.11.2026 | Aylık geri yükleme testi (RIP-015) eklendi, yayımlandı | Ece Tunalı | Selim Akdağ |
