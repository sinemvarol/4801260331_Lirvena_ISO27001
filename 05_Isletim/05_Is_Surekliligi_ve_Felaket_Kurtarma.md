# Bilgi Güvenliği Sürekliliği ve Felaket Kurtarma Planı

**Doküman kodu:** LRV-PLN-001  
**Sürüm:** 2.0  
**Sahip:** Barındırma ve Operasyon Müdürü  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 25.11.2026  
**Gözden geçirme tarihi:** 25.11.2027 ve her tatbikat sonrasında  
**ISO 27001 ilişkisi:** 8.1, A.5.29, A.5.30, A.8.13, A.8.14, A.7.11

## Amaç

Bir kesinti sırasında bilgi güvenliğinin korunmasını ve bulut müşterilerinin HBYS hizmetinin sözleşmedeki sürelerde (RTO 4 saat, RPO 1 saat) geri kazanılmasını planlar.

Plan 2024'ten beri vardır (sürüm 1.x). Sürüm 2.0'da şunlar eklendi:
- risk değerlendirmesi sonuçları
- iklim kaynaklı senaryo
- fidye yazılımı tatbikatı dersleri

## Kritik süreçler

| Süreç/hizmet | Sahip | Azami tolere edilebilir kesinti | RTO | RPO | Bağımlılık |
|---|---|---|---|---|---|
| Bulut HBYS (9 müşteri) | Barındırma ve Operasyon Müdürü | 8 saat (acil servislerde kâğıt sürece geçiş süresi) | 4 saat | 1 saat | VAR-002, VAR-003, VAR-009, VAR-010, VAR-008 |
| Bakanlık ve SGK veri gönderimi (bulut müşterileri adına) | Entegrasyon Ekip Lideri | 24 saat (kuyruk sonra gönderilebilir) | 8 saat | 0 (kuyruktaki veri kaybolmaz) | VAR-007, bulut HBYS |
| Uzaktan destek (yerinde kurulumlu 17 müşteri) | Müşteri Destek Müdürü | 8 saat | 4 saat | Uygulanmaz | VAR-005, VAR-008 |
| Güncelleme dağıtımı | Ürün Geliştirme Müdürü | 5 iş günü (acil yama hariç) | 2 iş günü | 24 saat (kod deposu) | VAR-001, VAR-016 |
| Kurumsal e-posta ve iletişim | BT Sistem Sorumlusu | 24 saat | 8 saat | Sağlayıcıya bağlı | VAR-011 (SaaS) |

## Senaryolar ve stratejiler

| Senaryo | Strateji | Bağlı risk |
|---|---|---|
| **Birincil veri merkezinin kullanılamaması** (enerji, soğutma, ağ veya bina olayı; aşırı sıcak dalgası dahil) | Bulut müşterileri Ankara FKM sahasına geçirilir. FKM'ye veri tabanları sürekli çoğaltılır, kapasite 9 müşterinin tamamını taşıyacak düzeydedir. Aşırı sıcak uyarısı (meteoroloji turuncu/kırmızı uyarı) olduğunda FKM geçişi için önceden hazırlık seviyesine geçilir: nöbetçi ekip belirlenir, çoğaltma gecikmesi saatlik izlenir | RSK-008 |
| **Fidye yazılımı** | Etkilenen ortam ağdan ayrılır. Temiz olduğu doğrulanan yedekten (Ocak 2027'den itibaren değiştirilemez kopyadan) yeni ortama geri yükleme yapılır. Kimlik altyapısı (VAR-008) önce temizlenir. Yedeklerin de şifrelenmiş olabileceği varsayımıyla FKM kopyası ayrıca doğrulanır | RSK-004, RSK-015 |
| **Kritik tedarikçi kesintisi** (veri merkezi, e-posta SaaS) | Veri merkezi için FKM. E-posta için kriz iletişiminde şirket telefonları ve yedek iletişim grubu | RSK-013 |
| **Kritik personelin kullanılamaması** | İşletim kılavuzları (KAN-025), her kritik işlem için en az iki yetkin kişi | RSK-011 |
| **Ankara ofisinin kullanılamaması** | Tüm personel uzaktan çalışır. Üretim ofise bağlı değildir | RSK-018 |

**Kesinti sırasında güvenlik (A.5.29):** FKM sahasında da şu kontroller üretimdekiyle aynı düzeyde uygulanır:
- MFA
- PAM üzerinden ayrıcalıklı erişim
- kayıt tutma
- yedek şifreleme
- ağ ayrımı

Kriz sırasında hiçbir güvenlik kontrolü Genel Müdürün yazılı kararı olmadan devre dışı bırakılamaz. Böyle bir karar olay kaydına yazılır.

## Kurtarma adımları

1. **Tetikleme:** Olay müdahale prosedürünce (PRC-004) Kritik seviyede sınıflandırılan ve RTO'yu tehdit eden olaylarda olay yöneticisi Genel Müdüre planın devreye alınmasını önerir. Karar Genel Müdürün, yokluğunda Barındırma ve Operasyon Müdürünündür.
2. **Kriz rolleri:**

   | Rol | Kim |
   |---|---|
   | Kriz lideri | Genel Müdür |
   | Teknik kurtarma lideri | Barındırma ve Operasyon Müdürü |
   | Güvenlik ve kanıt | BGYS Yöneticisi |
   | Müşteri iletişimi | Müşteri Destek Müdürü |
   | Hukuki bildirimler | Hukuk ve KVKK Sorumlusu |

3. **Teknik kurtarma:** FKM geçiş kılavuzu veya geri yükleme kılavuzu (PRC-003) adım adım uygulanır. Her adımın saati kayda alınır.
4. **İletişim:** Etkilenen müşterilere ilk bilgilendirme 1 saat içinde, sonrasında 2 saatte bir durum güncellemesi yapılır. Kişisel veri etkileniyorsa PRC-004'teki bildirim tablosu uygulanır.
5. **Normale dönüş:**
   - Birincil sahaya dönüş planlı bir bakım penceresinde yapılır.
   - Dönüşten önce veri tutarlılığı (kayıt sayısı ve sağlama değeri) doğrulanır.
   - Müşteri uygulama testini onaylar.
6. **Kanıtlar ve inceleme:** Zaman çizelgesi, kararlar ve kurtarma süreleri olay kaydına eklenir. 10 iş günü içinde olay sonrası inceleme yapılır.

## Test planı

| Test | Kapsam | Tarih | Başarı ölçütü | Sonuç | Düzeltme |
|---|---|---|---|---|---|
| Teknik FKM geçişi (önceki tatbikat) | 3 müşteri veri tabanının FKM'de açılması | 18.05.2025 | Geçiş 8 saat veya altı | Başarılı, 6 saat 40 dakika. Bir müşteride uygulama sunucusu yapılandırması elle düzeltildi | Yapılandırmalar şablona alındı (2025) |
| Masa başı fidye yazılımı tatbikatı | Olay ekibi, Genel Müdür, Hukuk; senaryo: 9 bulut müşterisinin şifrelenmesi | 19.11.2026 | Roller ve kararlar netleşmeli, bildirim süreleri hesaplanmalı, kurtarma sırası belirlenmeli | Başarılı (KAN-008). İki ders: Siber Güvenlik Başkanlığı iletişim bilgisinin güncel olmadığı fark edildi ve aynı gün güncellendi. Kimlik altyapısının kurtarma sırasında ilk sıraya alınması gerektiği netleşti | Plan sürüm 2.0'a işlendi |
| Aylık geri yükleme testi | Rastgele seçilen bir müşteri veri tabanı | Her ay (ilk test Kasım 2026) | 4 saat içinde ve bütünlük doğrulamasıyla | Kasım 2026: başarılı, 2 saat 50 dakika (KAN-015) | |
| Teknik FKM geçiş tatbikatı | 9 müşterinin tamamı, hafta sonu bakım penceresinde | 14.03.2027 (planlı) | Tüm müşteriler 8 saat içinde FKM'de, RPO 1 saat veya altı | Planlı (RIP-008) | |

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Ece Tunalı (Barındırma ve Operasyon Müdürü) | Taslak | 21.11.2026 |
| Gözden geçiren | Deniz Karaca (BGYS Yöneticisi) | Uygun | 24.11.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 25.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 12.03.2024 | İlk FKM planı | Ece Tunalı |
| 1.1 | 02.06.2025 | Mayıs 2025 tatbikatı dersleri | Ece Tunalı |
| 2.0 | 25.11.2026 | BGYS risk değerlendirmesi, iklim kaynaklı senaryo, kesinti sırasında güvenlik ve fidye yazılımı tatbikatı dersleri eklendi | Ece Tunalı |
