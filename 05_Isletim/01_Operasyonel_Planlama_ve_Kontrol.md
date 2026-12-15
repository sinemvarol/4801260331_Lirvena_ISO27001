# Operasyonel Planlama ve Kontrol

**Doküman kodu:** LRV-OPS-001  
**Sürüm:** 1.1  
**Sahip:** Barındırma ve Operasyon Müdürü  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 10.12.2026  
**Gözden geçirme tarihi:** 05.11.2027  
**ISO 27001 ilişkisi:** 8.1 ve A.5.7, A.5.37, A.7.6, A.7.8, A.7.12, A.7.13, A.8.6, A.8.8, A.8.9, A.8.15, A.8.16, A.8.17, A.8.20, A.8.23

## Amaç

Risk işleme planının ve BGYS süreçlerinin planlandığı gibi yürütülmesi için operasyonel kriterleri tanımlar. Ayrıca şunları düzenler:
- planlı ve beklenmeyen değişikliklerin kontrolü
- dış kaynaklı süreçlerin izlenmesi
- Uygulanabilirlik Bildirgesinde bu belgeye bağlanan barındırma işletim kontrolleri

## Operasyonel kriterler

| Süreç | Kriter | Sorumlu | Kayıt | Sapma halinde eylem |
|---|---|---|---|---|
| Yama yönetimi (A.8.8) | Kritik zafiyetler 7 gün, yüksek zafiyetler 30 gün içinde kapatılır; aylık zafiyet taraması yapılır | Barındırma ve Operasyon Müdürü | KAN-033, KPI-01 | Süre aşımında risk kabul formu veya telafi edici kontrol; BGYS Yöneticisine bildirim |
| Yedekleme ve geri yükleme (A.8.13) | Günlük yedek başarı oranı %99 veya üstü; aylık geri yükleme testi 4 saat içinde başarılı | Barındırma ve Operasyon Müdürü | PRC-003, KAN-015, KPI-04 | Başarısız testte olay kaydı ve düzeltici faaliyet |
| Kapasite yönetimi (A.8.6) | İşlemci, bellek ve depolama kullanımı %75 eşiğini 3 gün üst üste aşmaz | Barındırma ve Operasyon Müdürü | Aylık kapasite raporu | Eşik aşımında 30 gün içinde kapasite artırımı planı |
| Kayıt tutma (A.8.15) | Tüm üretim sunucuları, güvenlik duvarı, VPN ve PAM kayıtları merkezi kayıt sunucusuna gönderilir; altyapı kayıtları 2 yıl saklanır | Barındırma ve Operasyon Müdürü | Kayıt sunucusu kapsam raporu | Kayıt göndermeyen sistem 24 saat içinde düzeltilir |
| İzleme (A.8.16) | Kimlik doğrulama hatası, ayrıcalıklı hesap kullanımı, kiracılar arası erişim denemesi ve fidye yazılımı belirtileri için alarm kuralları; mesai içi 15 dakikada ilk değerlendirme | Bilgi Güvenliği Uzmanı | Alarm kayıtları | Gerçek olayda PRC-004 başlatılır; mesai dışı nöbet planı 2027 Q1 |
| Saat senkronizasyonu (A.8.17) | Tüm sunucular merkezi zaman sunucusuyla senkron; sapma 1 saniyeden az | Barındırma ve Operasyon Müdürü | İzleme alarmı | Sapan sunucu aynı gün düzeltilir |
| Yapılandırma yönetimi (A.8.9) | Yeni sunucular temel yapılandırma şablonuyla kurulur; şablon dışı ayar değişiklik kaydı gerektirir | Barındırma ve Operasyon Müdürü | Değişiklik kaydı | Şablon dışı sunucu 30 gün içinde uyumlu hale getirilir |
| Ağ güvenliği (A.8.20) | Güvenlik duvarı kuralları yılda bir gözden geçirilir; her kuralın sahibi ve gerekçesi vardır | Barındırma ve Operasyon Müdürü | Kural gözden geçirme tutanağı | Sahipsiz kurallar kapatılır |
| Web filtreleme (A.8.23) | Tüm şirket cihazlarında DNS tabanlı filtreleme açık | BT Sistem Sorumlusu | MDM uyum raporu | Filtresiz cihaz ağdan ayrılır |
| Tehdit istihbaratı (A.5.7) | Ulusal ve sektörel güvenlik bültenleri haftalık okunur; ilgili bulgular haftalık operasyon toplantısında değerlendirilir | Bilgi Güvenliği Uzmanı | Haftalık toplantı notu | Kritik bulguda acil yama veya risk gözden geçirmesi (REG-014) |
| Veri merkezi işlemleri (A.7.6, A.7.8, A.7.12, A.7.13) | Kabin ziyaretleri önceden iş emriyle bildirilir, en az iki kişiyle yapılır; ekipman yerleşim planı ve bakım sözleşmeleri günceldir | Barındırma ve Operasyon Müdürü | Ziyaret iş emri, bakım kaydı | İş emrisiz ziyaret olay olarak kaydedilir |
| İşletim kılavuzları (A.5.37) | Kritik işlemler (geri yükleme, FKM geçişi, sürüm dağıtımı, Bakanlık servis yapılandırması) yazılı kılavuzla yapılır | Ürün Geliştirme Müdürü ve Barındırma ve Operasyon Müdürü | KAN-025 | Kılavuzsuz kritik işlem için kılavuz 30 gün içinde yazılır |
| Devreye alma sonrası doğrulama (8.1, 8.3) | Risk işleme planındaki her teknik eylem ve güvenlik yapılandırma değişikliği devreye alındıktan sonra en geç 10 iş günü içinde, eylemi uygulayandan farklı bir kişi tarafından başarı ölçütüne göre doğrulanır ve doğrulama kaydı kanıt indeksine eklenir | Eylemin sorumlusu (doğrulayan: Bilgi Güvenliği Uzmanı veya başka bir yetkili) | Kanıt indeksi (REG-003) | Doğrulama başarısızsa eylem “Sürüyor” durumuna döner ve olay veya düzeltici faaliyet kaydı açılır (DUF-002'den çıkan kural) |
| Risk işleme planı takibi (8.3) | Her RIP satırının durumu aylık güncellenir; hedef tarihi geçen eylem Genel Müdüre raporlanır | BGYS Yöneticisi | REG-008, ILT-007 | Yeni hedef tarih ve gerekirse risk kabulünün yeniden değerlendirilmesi |

## Planlı değişiklikler

- **Ürün ve altyapı değişiklikleri:** PRC-001'deki değişiklik yönetimi sürecine göre yapılır. Değişiklik Danışma Toplantısı haftalık toplanır.
- **BGYS'nin kendisini etkileyen önemli değişiklikler:** Madde 6.3'e göre değişiklik planıyla yürütülür. 2026–2027 dönemindeki ana değişiklik DEG-001'dir (uzaktan destek modelinin PAM'e geçişi, 03_Planlama/07_Degisiklik_Plani.md).
- **Risk değerlendirmesi:** Her planlı değişiklik, risk değerlendirmesi gerektirip gerektirmediği açısından değerlendirilir. Örnekler: yeni bulut müşteri modeli, yeni kritik tedarikçi, yeni veri türü. Gerekiyorsa risk gözden geçirme kaydına (REG-014) işlenir.

## Beklenmeyen değişiklikler

Beklenmeyen bir değişiklik olduğunda şu adımlar izlenir:

1. **Etki analizi:** Barındırma ve Operasyon Müdürü ile BGYS Yöneticisi 2 iş günü içinde etkiyi değerlendirir. Örnekler:
   - acil yama
   - tedarikçinin hizmet koşullarını tek taraflı değiştirmesi
   - Bakanlığın kısa süreli yeni bir zorunluluk getirmesi
   - kritik bir personelin ani ayrılışı
2. **Değerlendirme soruları:**
   - Hangi varlık ve riskler etkileniyor?
   - Mevcut kontroller yeterli mi?
   - Müşteriye veya otoriteye bildirim gerekiyor mu?
3. **Zarar azaltma:**
   - Etkisi Yüksek veya Kritik olabilecek değişikliklerde geçici telafi edici kontrol uygulanır (ör. ek izleme, erişim kısıtlaması).
   - Risk kaydı güncellenir.
   - Durum Genel Müdüre bildirilir.
4. **Geriye dönük gözden geçirme:** Acil değişiklikler sonraki Değişiklik Danışma Toplantısında geriye dönük gözden geçirilir.

## Dış kaynaklı süreçler

Lirvena'nın dış kaynakla yürüttüğü ve BGYS'yi etkileyen süreçler:
- veri merkezi barındırma (fiziksel güvenlik, enerji, soğutma)
- FKM barındırma
- kurumsal e-posta ve işbirliği
- SMS gönderimi
- mali müşavirlik
- dış sızma testi

Bu süreçler A.5.19–A.5.23 kontrolleriyle yönetilir.

**Tedarikçi değerlendirme yöntemi:** Kritik tedarikçiler 10 soruluk güvenlik değerlendirme formuyla puanlanır. Her soru 10 puandır, toplam 100'dür. Sorular şu konuları kapsar:
- bağımsız güvenlik belgesi veya raporu
- erişim kontrolü
- olay bildirim süresi
- alt tedarikçi yönetimi
- veri yerleşimi
- yedekleme ve süreklilik
- fiziksel güvenlik
- personel gizlilik taahhüdü
- sözleşme sonu veri iadesi
- denetim hakkı

| Puan | Karar |
|---|---|
| 70 ve üstü | Kabul |
| 50–69 | Eylem planıyla kabul; 3 ay sonra yeniden değerlendirme |
| 50 altı | Hasta verisine veya kritik hizmete erişim verilmez |

Sonuçlar REG-010'da tutulur. Kritik tedarikçiler yılda bir yeniden değerlendirilir. Veri merkezi için üç ayda bir SLA raporu incelenir (A.5.22, 2027 Ocak'tan itibaren).

**Sözleşme maddeleri:** Kritik tedarikçi sözleşmelerinde şu maddeler bulunur:
- gizlilik
- olay bildirimi (en geç 24 saat)
- alt tedarikçi kullanımında bildirim
- denetim veya bağımsız rapor sağlama
- sözleşme sonunda veri iadesi ve imhası

Veri merkezi sözleşmesine ayrıca enerji, soğutma kapasitesi ve aşırı sıcak senaryosuna ilişkin ek madde eklenmektedir (RIP-008).

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Ece Tunalı (Barındırma ve Operasyon Müdürü) | Taslak | 28.10.2026 |
| Gözden geçiren | Deniz Karaca (BGYS Yöneticisi) | Uygun | 02.11.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay (v1.0), Onay (v1.1) | 05.11.2026, 10.12.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 28.10.2026 | İlk taslak | Ece Tunalı |
| 1.0 | 05.11.2026 | SoA'da bu belgeye bağlanan kontrollerin işletim kriterleri eklendi, onaylandı | Ece Tunalı |
| 1.1 | 10.12.2026 | Devreye alma sonrası doğrulama kriteri eklendi (DUF-002, YGG-003) | Ece Tunalı |
