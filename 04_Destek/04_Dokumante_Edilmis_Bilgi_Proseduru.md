# Dokümante Edilmiş Bilginin Kontrolü Prosedürü

**Doküman kodu:** LRV-PRC-005  
**Sürüm:** 1.1  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 25.11.2026  
**Gözden geçirme tarihi:** 01.10.2027  
**ISO 27001 ilişkisi:** 7.5, A.5.33, A.7.14, A.8.10

## Amaç

BGYS belgelerinin ve kayıtlarının oluşturulmasını, onaylanmasını, erişimini, korunmasını, değişikliğini, saklanmasını ve imhasını düzenler. Lirvena'nın ISO 9001 kalite yönetim sistemiyle ortak belge yönetim altyapısını kullanır. BGYS belgelerinin içerik sahipliği ve onayı bu prosedüre göre yürütülür.

## Tanımlama ve biçim

- **Doküman kodu:** `LRV-TÜR-NNN` biçimindedir. Örnek: LRV-POL-002, LRV-PRC-001.

| Tür kodu | Anlamı |
|---|---|
| POL | Politika |
| PRC | Prosedür |
| WFL | İş akışı |
| MET | Metodoloji |
| PLN | Plan |
| OPS | Operasyonel belge |
| DOC | Diğer belgeler |
| REG | Kayıt |
| AUD | Tetkik |
| MGT | Yönetimin gözden geçirmesi |

- **Kimlik tabloları:** Kayıtların içindeki satır kimlikleri sabittir ve tüm belgelerde aynı yazılır:

| Kimlik | Kayıt türü |
|---|---|
| VAR | Varlık |
| RSK | Risk |
| RIP | Risk işleme planı |
| KAN | Kanıt |
| KPI | Performans göstergesi |
| HDF | Hedef |
| OLY | Olay |
| BUL | Tetkik bulgusu |
| DUF | Düzeltici faaliyet |
| EGT | Eğitim |
| ILT | İletişim |
| TED | Tedarikçi |
| RDG | Risk gözden geçirme |
| TET | İç tetkik |
| GZL | Kontrol testi gözlemi |
| IYL | Sürekli iyileştirme |
| YGG | Yönetimin gözden geçirmesi kararı |
| KUA / KTF | Kontrol uygulama açıklaması / kontrol test formu |
| DEG | Değişiklik |

- **Sürümleme:** Taslaklar 0.x, ilk yayın 1.0 olarak numaralanır. İçerik değişikliği alt sürümü (1.1), kapsam veya yapı değişikliği ana sürümü (2.0) artırır.
- **Zorunlu başlık bilgileri:** Her belgede kod, sürüm, sahip, onaylayan, yayın tarihi, gözden geçirme tarihi ve ilgili ISO maddesi bulunur. Belge sonunda onay tablosu ve değişiklik geçmişi yer alır.
- **Sınıflandırma:** Belgeler POL-004'teki şemaya göre sınıflandırılır. BGYS belgelerinin varsayılan sınıfı "kurum içi"dir. Risk kaydı, SoA ve kanıtlar "gizli" sınıftadır.
- **Biçim:** Belgeler Markdown (.md), kayıtlar UTF-8 kodlu ve noktalı virgülle ayrılmış CSV olarak tutulur. Böylece sürüm kontrolü satır düzeyinde izlenebilir.

## Oluşturma ve onay

1. **Hazırlama:** Belge sahibi taslağı hazırlar ve doküman envanterine "Taslak" durumuyla ekler.
2. **Gözden geçirme:** Onay matrisinde (REG-021) belirtilen rol içeriği ve bağlantılı kimlikleri kontrol eder. Bu kontrol için tutarlılık aracı (TOOL-001) çalıştırılır.
3. **Onay:** Onaylayan, belgenin onay tablosuna adını, kararını ve tarihini yazar.
4. **Yayın:** BGYS Yöneticisi belgeyi yayımlar, envanterde durumu "Yayında" yapar ve gerekiyorsa İletişim Planına göre duyurur.

## Erişim ve dağıtım

- **Depolama:** BGYS belgeleri kurum içi sürüm kontrollü belge deposunda tutulur.
  - **Yazma yetkisi:** BGYS Yöneticisi ve Bilgi Güvenliği Uzmanı. Belge sahipleri değişiklik isteği açar.
  - **Okuma yetkisi:** "Kurum içi" sınıftakiler tüm çalışanlara açıktır. "Gizli" sınıftakiler yalnız rol-yetki matrisindeki yetkililere açıktır.
- **Çalışanlara dağıtım:** Yayımlanan politikalar kurum içi bilgi portalına salt okunur PDF olarak da konur.
- **Dış paylaşım:** Müşteri veya denetçi gibi dış taraflara belge yalnız BGYS Yöneticisinin onayıyla, şifreli bağlantıyla ve süreli paylaşılır. Paylaşım kayda alınır.
- **İç tetkikçi erişimi:** İç tetkikçi tetkik süresince tüm BGYS belgelerine okuma erişimine sahiptir.

## Değişiklik kontrolü

- **Talep:** Değişiklik talebi belge deposunda bir değişiklik isteği olarak açılır. İstekte gerekçe ve etkilenen kimlikler (ör. RSK-005, A.8.10) yazılır.
- **Kayıt:** Her değişiklik belgenin değişiklik geçmişine ve 09_Ekler/03_Degisiklik_Gecmisi.csv kaydına işlenir.
- **Eski sürümler:** Geçersiz sürümler silinmez. Depo geçmişinde kalır, portaldan kaldırılır ve "geçersiz" olarak işaretlenir.
- **Geri alma:** Hatalı bir yayın, depo geçmişindeki önceki onaylı sürüme dönülerek geri alınır.

## Saklama ve imha

| Belge/kayıt türü | Saklama süresi | Ortam | Koruma | İmha | Sahip |
|---|---|---|---|---|---|
| Politika, prosedür, iş akışı | Geçerliliği sona erdikten sonra 5 yıl | Belge deposu | Sürüm kontrolü, erişim yetkisi | Depodan arşive taşınır, süre sonunda silinir | BGYS Yöneticisi |
| Risk kaydı, SoA, risk işleme planı | Her sürüm 5 yıl | Belge deposu | Gizli sınıf | Süre sonunda silinir | BGYS Yöneticisi |
| İç tetkik ve yönetimin gözden geçirmesi kayıtları | 5 yıl | Belge deposu | Gizli sınıf | Süre sonunda silinir | Kalite Yönetim Sorumlusu / Genel Müdür |
| Olay kayıtları ve kanıtları | 5 yıl (hukuki süreç varsa süreç sonuna kadar) | Belge deposu ve şifreli kanıt alanı | Gizli, bütünlük için sağlama değeri | Güvenli silme | BGYS Yöneticisi |
| Müşteri sözleşmeleri ve veri işleme sözleşmeleri | Sözleşme bitiminden sonra 10 yıl | Belge yönetim sistemi ve kilitli arşiv | Gizli | Kâğıtlar imha makinesi, dosyalar güvenli silme | Hukuk ve KVKK Sorumlusu |
| Altyapı ve güvenlik kayıtları (log) | 2 yıl | Merkezi kayıt sunucusu | Değiştirilemez depolama | Otomatik silme | Barındırma ve Operasyon Müdürü |
| PAM oturum kayıtları | 1 yıl | PAM sunucusu | Şifreli | Otomatik silme | Müşteri Destek Müdürü |
| Destek talep ekleri | 30 gün | Talep sistemi | Gizli | Otomatik silme | Müşteri Destek Müdürü |
| Hasta verisi (bulut müşterileri) | Sözleşme süresince | Üretim veri tabanı ve yedekler | Çok gizli | Müşteri talimatıyla iade ve imha, imha tutanağı | Barındırma ve Operasyon Müdürü |
| Eğitim ve yetkinlik kayıtları | Ayrılıştan sonra 10 yıl | İK sistemi | Gizli | Güvenli silme | İK ve İdari İşler Müdürü |
| Hasta verisi içerebilen diskler | Kullanım sonuna kadar | Veri merkezi | Şifreli | Fiziksel imha ve imha tutanağı | Barındırma ve Operasyon Müdürü |

## Dış kaynaklı dokümanlar

Dış kaynaklı belgeler belge deposunun "dış kaynak" bölümünde kaydedilir. Kayıtta sürüm veya yayım tarihi ile en son kontrol tarihi bulunur. Güncellik takibinden şu roller sorumludur:
- Mevzuat: Hukuk ve KVKK Sorumlusu
- Bakanlık teknik belgeleri: Entegrasyon Ekip Lideri
- Standartlar ve tedarikçi sözleşmeleri: BGYS Yöneticisi

| Dış belge | Takip sıklığı | Sorumlu |
|---|---|---|
| TS ISO/IEC 27001:2022 ve ISO/IEC 27001:2022/Amd 1:2024 (lisanslı kopya, depoya konmaz) | Yıllık | BGYS Yöneticisi |
| 6698 sayılı KVKK ve Kişisel Sağlık Verileri Hakkında Yönetmelik | Aylık | Hukuk ve KVKK Sorumlusu |
| Sağlık Bilgi Yönetim Sistemleri Hakkında Yönetmelik ve Bakanlık sürüm notları | Haftalık | Entegrasyon Ekip Lideri |
| 7545 sayılı Siber Güvenlik Kanunu ve ikincil düzenlemeleri | Aylık | Hukuk ve KVKK Sorumlusu |
| Sağlık Bakanlığı Bilgi Güvenliği Politikaları Yönergesi | Yıllık | BGYS Yöneticisi |
| Kritik tedarikçi sözleşmeleri ve SLA'lar | Yıllık | İK ve İdari İşler Müdürü |

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 24.09.2026 |
| Gözden geçiren | Hakan Uysal (Kalite Yönetim Sorumlusu) | Uygun | 28.09.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay (v1.0), Onay (v1.1) | 01.10.2026, 25.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 24.09.2026 | İlk taslak (KYS doküman kontrol prosedüründen uyarlandı) | Deniz Karaca |
| 1.0 | 01.10.2026 | Onaylandı | Deniz Karaca |
| 1.1 | 25.11.2026 | PAM oturum kayıtları ve 30 günlük talep eki saklama süresi eklendi, onay matrisi (REG-021) ve tutarlılık aracı (TOOL-001) bağlandı | Deniz Karaca |
