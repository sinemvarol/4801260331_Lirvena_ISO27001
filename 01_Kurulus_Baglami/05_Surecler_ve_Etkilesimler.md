# BGYS Süreçleri ve Etkileşimleri

**Doküman kodu:** LRV-DOC-004  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 30.10.2026  
**Gözden geçirme tarihi:** 30.10.2027  
**ISO 27001 ilişkisi:** 4.4

## Amaç

BGYS süreçlerinin girdilerini, çıktılarını, sahiplerini ve birbirleriyle bağlantılarını gösterir. Lirvena'nın ISO 9001 kalite yönetim sistemiyle ortak kullanılan süreçler (doküman kontrolü, iç tetkik, düzeltici faaliyet) ayrıca işaretlenmiştir.

## Süreç haritası

| No | Süreç | Girdi | Temel faaliyet | Çıktı | Sahip | Bağlantılı süreç | Ölçüm |
|---|---|---|---|---|---|---|---|
| S01 | Bağlam ve kapsam yönetimi | İç/dış hususlar, ilgili taraf gereksinimleri, mevzuat takibi | Hususların ve gereksinimlerin yıllık gözden geçirilmesi | DOC-003, REG-005, DOC-002 | BGYS Yöneticisi | S02, S13 | Gözden geçirmenin zamanında yapılması |
| S02 | Risk yönetimi | Varlık envanteri, bağlam, olay ve tetkik sonuçları | Varlık ve risk değerlendirmesi, işleme planı, SoA güncellemesi | REG-007, REG-001, REG-008, REG-002 | BGYS Yöneticisi (kolaylaştırıcı); risk sahipleri | S01, S03–S10, S13 | İşleme planlarının hedef tarihte tamamlanma oranı |
| S03 | Doküman kontrolü (KYS altyapısı ortak) | Yeni veya değişen belge talebi | Kodlama, gözden geçirme, onay, yayın, arşiv | 00_Dokuman_Envanteri.csv, PRC-005 | BGYS Yöneticisi | Tüm süreçler | Gözden geçirme tarihi geçmiş belge sayısı |
| S04 | Erişim ve kimlik yönetimi | İK işe giriş, görev değişikliği ve ayrılış bildirimleri; erişim talepleri | Hesap açma, yetkilendirme, üç aylık gözden geçirme, kapatma | Erişim kayıtları, KAN-002, KAN-023 | BT Sistem Sorumlusu | S02, S07, S11 | KPI-03, KPI-05 |
| S05 | Güvenli geliştirme ve değişiklik yönetimi | Ürün gereksinimleri, Bakanlık sürüm notları, hata kayıtları | Güvenlik gereksinimi, kod inceleme, SAST, test, Bakanlık uyum kapısı, imzalı sürüm | Sürüm paketleri, KAN-017, KAN-020 | Ürün Geliştirme Müdürü | S02, S06, S08 | Kritik bulgu ile çıkan sürüm sayısı |
| S06 | Barındırma ve işletim | Müşteri SLA'ları, kapasite verileri, zafiyet taramaları | İzleme, yama, yedekleme, geri yükleme testi, kapasite planlama | OPS-001 kayıtları, KAN-015, KAN-033 | Barındırma ve Operasyon Müdürü | S02, S08, S09 | KPI-01, KPI-04 |
| S07 | Uzaktan destek erişimi | Müşteri destek talebi ve müşteri onayı | Zaman sınırlı, kişiye özel ve kayıtlı erişim | Oturum kayıtları (PRC-002, WFL-001) | Müşteri Destek Müdürü | S04, S08 | Ortak hesapla yapılan oturum sayısı (hedef 0) |
| S08 | Olay yönetimi | Çalışan bildirimleri, izleme alarmları, müşteri bildirimleri | Sınıflandırma, müdahale, bildirim (müşteri 24 saat, SGB gecikmesiz), öğrenme | REG-011 olay kaydı, PRC-004 | BGYS Yöneticisi | S02, S09, S14 | Olay kapatma süresi |
| S09 | İş sürekliliği ve felaket kurtarma | İş etki analizi, SLA'lar, risk kaydı | FKM planı, yıllık tatbikat | PLN-001, KAN-024 | Barındırma ve Operasyon Müdürü | S06, S08 | Tatbikatta RTO'ya uyum |
| S10 | Tedarikçi yönetimi | Yeni tedarikçi talebi, sözleşme yenilemeleri | Güvenlik değerlendirmesi, sözleşme maddeleri, yıllık izleme | REG-010, KAN-005 | İK ve İdari İşler Müdürü | S02, S09 | Değerlendirilmiş kritik tedarikçi oranı |
| S11 | Yetkinlik ve farkındalık | Rol gereksinimleri, risk kaydı, olay dersleri | Genel ve rol bazlı eğitim, oltalama simülasyonu | Eğitim kaydı, KAN-009, KAN-010 | BGYS Yöneticisi ve İK ve İdari İşler Müdürü | S04, S08 | KPI-02, eğitim tamamlama oranı |
| S12 | İzleme ve ölçme | KPI tanımları, sistem verileri | Aylık KPI hesaplama ve analiz | 06_Performans_Degerlendirme/01_Izleme_Olcme_Plani.csv | BGYS Yöneticisi | S13, S14 | KPI raporunun zamanında yayımlanması |
| S13 | İç tetkik (KYS ile ortak program) | Tetkik programı, önceki bulgular, risk kaydı | Planlama, örnekleme, nesnel kanıt toplama, raporlama | AUD-001 | Kalite Yönetim Sorumlusu (BGYS işletiminde görevi yoktur) | S14, S15 | Programın gerçekleşme oranı |
| S14 | Yönetimin gözden geçirmesi | Tetkik sonuçları, KPI'lar, olaylar, risk durumu, ilgili taraf geri bildirimleri | Karar toplantısı | MGT-001, kaynak ve değişiklik kararları | Genel Müdür | Tüm süreçler | Kararların zamanında uygulanması |
| S15 | Uygunsuzluk ve düzeltici faaliyet (KYS ile ortak) | Tetkik bulguları, olaylar, başarısız kontrol testleri, KPI sapmaları | Anlık düzeltme, kök neden analizi, düzeltici faaliyet, etkinlik kontrolü | 07_Iyilestirme kayıtları | BGYS Yöneticisi | S02, S13, S14 | Süresinde kapatılan düzeltici faaliyet oranı |

## Planla-Uygula-Kontrol Et-Önlem Al döngüsü

| Aşama | Süreçler | Bu projedeki belgeler | Sonraki aşamaya aktarılan |
|---|---|---|---|
| **Planla** | S01, S02 | Bağlam, kapsam, politika, risk metodolojisi, varlık envanteri, risk kaydı, risk işleme planı, SoA, hedefler, değişiklik planı (01_, 02_, 03_ klasörleri) | Risk işleme planındaki her eylem bir SoA kontrolüne (A.x.y) ve bir kanıt kimliğine (KAN-xxx) bağlanır |
| **Uygula** | S03–S11 | Destek ve işletim belgeleri, politika ve prosedürler (04_, 05_, 10_ klasörleri) | Kontroller kayıt ve kanıt üretir; kanıtlar 08_EkA_Kontrol_Kanitlari altında indekslenir |
| **Kontrol et** | S12, S13 | KPI'lar, kontrol testleri ve iç tetkik (06_, 08_ klasörleri) | Başarısız veya kısmen etkili test ve tetkik bulgusu düzeltici faaliyet kaydı açar |
| **Önlem al** | S14, S15 | Yönetimin gözden geçirmesi ve düzeltici faaliyetler (06_, 07_ klasörleri) | Çıktılar yeni bir risk değerlendirmesini veya SoA revizyonunu tetikleyerek Planla aşamasına geri döner |

**İzlenebilirlik zinciri (örnek):** VAR-005 uzaktan destek altyapısı → RSK-001 ortak hesapla yetkisiz erişim → RIP-001 kişiye özel hesap, MFA ve PAM → A.8.2 / A.8.5 → KAN-003 / KAN-004 → KPI-03 ayrıcalıklı hesap gözden geçirme oranı → iç tetkik bulgusu → düzeltici faaliyet.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 24.10.2026 |
| Gözden geçiren | Hakan Uysal (Kalite Yönetim Sorumlusu) | Uygun | 28.10.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 30.10.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 24.10.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 30.10.2026 | Onaylandı | Deniz Karaca |
