# Kontrol Uygulama ve Etkinlik Testi: A.7.2

**Doküman kodu:** LRV-KTF-07  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 25.11.2026  
**Gözden geçirme tarihi:** 25.11.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Fiziksel giriş kontrolünün ofise ve veri merkezi kabinlerine yetkisiz girişi önlemede etkili olup olmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.7.2
- **Kuruluşa özgü kontrol adı:** Kartlı giriş, ziyaretçi kaydı ve refakat; veri merkezine iş emriyle giriş
- **Kontrol sahibi:** İK ve İdari İşler Müdürü (Zeynep Koral)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-016
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **Ofis:** Çalışanlar kişiye özel kartla girer. Ziyaretçiler kayda alınır, ziyaretçi kartı verilir ve refakat edilir.
- **Ağ dolabı ve arşiv:** Kilitlidir.
- **Veri merkezi:** Ziyaretler iş emriyle ve iki kişiyle yapılır.

## Test amacı ve yöntemi

- **Amaç:** İşletim etkinliği (01–24.11.2026).
- **Yöntem:**
  - **Gözlem:** 25.11.2026 sabahı resepsiyonda 1 saat süreyle ziyaretçi kabulü izlendi.
  - **Belge inceleme:** Ziyaretçi defteri ve kartlı giriş kayıtları.
  - **Yeniden uygulama:** Ağ dolabı ve arşiv dolabının kilitli olup olmadığı denendi.
  - **Karşılaştırma:** Veri merkezi sağlayıcısının giriş kaydı iş emirleriyle karşılaştırıldı.
- **Örneklem:**
  - Kasım ayındaki 41 ziyaretçi kaydından rastgele 20
  - Kasım ayının tüm kapı alarmları
  - Kasım ayının tüm veri merkezi ziyaretleri (3)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Örneklemdeki 20 ziyaretçi kaydında kimlik görüldü işareti, giriş-çıkış saati, refakatçi ve refakatçi imzası tam | KAN-012 | 19/20 tam. 1 kayıtta (ZYR-2611-17) refakatçi adı yazılı ama imzası yok |
| 2 | Ziyaretçi kartlarının tamamı çıkışta iade edilmiş | KAN-012 | Uygun. 20/20 |
| 3 | Kapı açık kalma alarmları 5 dakika içinde kapanmış ve nedeni kaydedilmiş | KAN-012 | Uygun. 3 alarm, en uzunu 2 dakika (kargo teslimi) |
| 4 | Ağ dolabı ve İK arşiv dolabı kilitli, anahtar teslim kaydı güncel | KAN-012 | Uygun. Her ikisi kilitli. Anahtar kaydında 2 teslim var, ikisi de iade edilmiş |
| 5 | Veri merkezi ziyaretlerinin tamamı iş emirli ve iki kişili | KAN-012 | Uygun. 3/3 ziyaret iş emirli, 3/3 iki kişili, sağlayıcı kaydıyla uyumlu |
| 6 | Gözlem sırasında ziyaretçiler kayıt ve refakat kuralına uygun kabul ediliyor | Gözlem notu (KAN-012) | Uygun. 2 ziyaretçi kayda alındı, kart verildi, refakatçi resepsiyona geldi |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:** Kontrolün tüm unsurları (kartlı giriş, kart iadesi, kilitli dolaplar, veri merkezi iş emri) tasarlandığı gibi çalışıyor.
- **Eksik imza:** ZYR-2611-17 kaydındaki eksik imza tek bir belgelendirme eksiğidir. Resepsiyon görevlisinin beyanı ve kartlı giriş kaydı, ziyaretçinin refakatçiyle girip çıktığını doğrulamaktadır.
- **Neden uygunsuzluk sayılmadı:** Refakat fiilen yapılmış, eksik olan yalnız imzadır. Bu nedenle uygunsuzluk değil **gözlem (GZL-01)** olarak kaydedildi.

**Bulgu veya düzeltici faaliyet:** Yok. GZL-01 (iyileştirme önerisi: ziyaretçi kaydının elektronik sisteme taşınması ve refakatçi onayının zorunlu alan yapılması) sürekli iyileştirme kaydına aktarılacak.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 25.11.2026 |
| Gözden geçiren | Zeynep Koral (İK ve İdari İşler Müdürü, kontrol sahibi) | Uygun | 25.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 25.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 25.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
