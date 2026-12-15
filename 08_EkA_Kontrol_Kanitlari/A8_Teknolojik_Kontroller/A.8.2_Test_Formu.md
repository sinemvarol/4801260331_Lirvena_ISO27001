# Kontrol Uygulama ve Etkinlik Testi: A.8.2

**Doküman kodu:** LRV-KTF-09  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 30.11.2026  
**Gözden geçirme tarihi:** Yeniden test Mart 2027 (DUF-001 sonrası)  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Ayrıcalıklı erişim haklarının tasarlandığı gibi uygulanıp uygulanmadığını ve RSK-001 ile RSK-007'yi azaltmada etkili olup olmadığını risk ve kanıt bağlantılarıyla değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.8.2
- **Kuruluşa özgü kontrol adı:** Ayrıcalıklı hesapların envanterle yönetilmesi, PAM üzerinden kullanılması ve üç ayda bir gözden geçirilmesi
- **Kontrol sahibi:** BT Sistem Sorumlusu (Kaan Öztürk)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı). Kontrolün işletiminde görevi yoktur.
- **Bağlantılı riskler:** RSK-001, RSK-007
- **SoA durumu:** Uygulanabilir, Kısmen

## Uygulama tasarımı

- **Envanter ve onay:** BT Sistem Sorumlusu tüm ayrıcalıklı hesapları envanterde tutar. Her hesabın bir sahibi ve onayı olur.
- **Teknik koruma:** Etkileşimli ayrıcalıklı hesaplarda MFA zorunludur. Müşteri sunucularına erişim PAM üzerinden ve kayıtlı yapılır.
- **Ayrılış:** Ayrılan personelin hesapları son iş günü kapatılır (WFL-002).
- **Gözden geçirme:** Varlık sahipleri üç ayda bir tüm hesapları gözden geçirir.

## Test amacı ve yöntemi

- **Amaç:** Tasarımın uygunluğunu ve Kasım 2026'daki işletim etkinliğini doğrulamak.
- **Yöntem:**
  - **Yapılandırma kontrolü:** Dizin hizmetindeki ayrıcalıklı grupların dışa aktarımı envanterle karşılaştırıldı.
  - **Belge inceleme:** Gözden geçirme tutanağı ve ayrılış kayıtları.
  - **Yeniden uygulama:** Ayrılış tarihleri ile hesap kapatma tarihleri tek tek karşılaştırıldı.
  - **Kayıt sorgusu:** VPN ve PAM kayıtları.
- **Örneklem:**
  - Ayrıcalıklı hesapların tamamı (47)
  - Kasım 2026'da test tarihine kadar gerçekleşen ayrılışların tamamı (3)
  - Pilot müşterilerde 26–30.11.2026 arasındaki uzaktan destek oturumlarının tamamı (11)
- **Test tarihi:** 25.11.2026. Pilot oturumları için ek kontrol 30.11.2026'da yapıldı.

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Dizindeki ayrıcalıklı grup üyeleri ile envanter birebir aynı | KAN-003 | Uygun. Dizin 47, envanter 47 hesap, fark yok |
| 2 | Her ayrıcalıklı hesabın sahibi ve onayı kayıtlı | KAN-003 | **Uygun değil.** 45/47. Eski test otomasyonuna ait iki servis hesabının (SVC-11, SVC-12) sahibi ve onayı yok; hesaplar 2024'ten beri kullanılmamış |
| 3 | Q4-2026 üç aylık gözden geçirmesi yapılmış ve tutanağa bağlanmış | KAN-002 | Uygun. Gözden geçirme 20–24.11.2026'da yapıldı. Adım 2'deki iki hesap gözden geçirmede de "sahibi belirsiz" olarak işaretlenmişti |
| 4 | Etkileşimli ayrıcalıklı hesapların tamamında MFA açık | KAN-003, KAN-004 | Uygun. 39/39 etkileşimli hesapta MFA açık. Kalan 8 hesap etkileşimli oturumu kapalı servis hesabıdır |
| 5 | Kasım 2026'da test tarihine kadar ayrılan personelin tüm hesapları son iş günü kapatılmış | KAN-023 | **Uygun değil.** 2/3. Destek uzmanı AYR-2611-01'in son iş günü 06.11.2026 iken VPN ve talep sistemi hesapları 15.11.2026'da kapatıldı (9 gün gecikme). Dizin hesabı zamanında kapatılmıştı |
| 6 | Kapatılmayan sürede hesapla erişim yapılmamış | VPN kayıtları (KAN-003 ekinde özet) | Uygun. 06–15.11.2026 arasında AYR-2611-01 hesabıyla VPN girişi veya giriş denemesi yok |
| 7 | Pilot müşterilerdeki uzaktan destek oturumlarının tamamı PAM üzerinden, müşteri onaylı ve kayıtlı | KAN-003 | Uygun. 11/11 oturum PAM kayıtlı. 10'u müşteri onaylı, 1'i önceden onaylı acil pencereyle açılmış ve müşteri aynı gün bilgilendirilmiş |

## Değerlendirme

**Sonuç:** Kısmen etkili

**Gerekçe:**
- **Çalışan kısımlar:**
  - Envanterin tamlığı
  - MFA kapsamı
  - PAM üzerinden kayıtlı erişim (pilot)
  - Üç aylık gözden geçirmenin yapılması

  Bu kısımlar tasarlandığı gibi çalışıyor ve RSK-001'i azaltma yönünde etkili.
- **Çalışmayan kısımlar:**
  - **Servis hesapları:** Gözden geçirme sahipsiz servis hesaplarını yakalamış, ancak kontrol hesap açılırken sahip atanmasını zorunlu kılmadığı için sorun oluşmuş.
  - **Ayrılış:** 01.11.2026'da devreye alınan ayrılış iş akışına rağmen bir hesap 9 gün geç kapatılmış. Bu, RSK-007'nin işleme planının (RIP-007) beklenen sonucu (son iş günü %100 kapatma) üretmediğini gösterir. Kötüye kullanım olmamıştır, ancak kontrol tasarlandığı gibi işlememiştir.
- **KPI etkisi:**
  - KPI-03: 44/47 = %93,6 (hedef %100)
  - KPI-05: test anında 2/3. Kasım sonu itibarıyla 27.11.2026 ayrılışı da dahil 3/4 = %75 (hedef %100)

**Bulgu veya düzeltici faaliyet:**
- **Ayrılış gecikmesi:** Uygunsuzluk olarak kaydedildi → **DUF-001** (kök neden analizi ve düzeltici faaliyet, 07_Iyilestirme).
- **Sahipsiz servis hesapları:**
  - Anlık düzeltme: SVC-11 ve SVC-12 26.11.2026'da devre dışı bırakıldı, 30 gün sonra silinecek.
  - İyileştirme önerisi: servis hesabı talep formuna zorunlu sahip alanı eklenmesi.
- **Risk kaydına etkisi:** RSK-007'nin artık risk hedefi değişmedi. Ancak hedefin teyidi DUF-001'in etkinlik kontrolüne bağlandı.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 25.11.2026 |
| Gözden geçiren | Kaan Öztürk (BT Sistem Sorumlusu, kontrol sahibi) | Uygun, bulgular kabul edildi | 26.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 30.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 25.11.2026 | Test yapıldı, taslak sonuçlar | Selin Aydın |
| 1.0 | 30.11.2026 | Pilot oturum kontrolü (adım 7) eklendi, onaylandı | Selin Aydın |
