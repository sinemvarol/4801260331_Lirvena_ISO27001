# Kontrol Uygulama ve Etkinlik Testi: A.8.13

**Doküman kodu:** LRV-KTF-11  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 27.11.2026  
**Gözden geçirme tarihi:** Şubat 2027 (değiştirilemez kopya sonrası yeniden test)  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Yedekleme kontrolünün sözleşmedeki RTO ve RPO taahhütlerini karşılayacak biçimde çalışıp çalışmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.8.13
- **Kuruluşa özgü kontrol adı:** Şifreli, iki sahaya kopyalanan yedekler ve aylık rastgele geri yükleme testi
- **Kontrol sahibi:** Barındırma ve Operasyon Müdürü (Ece Tunalı)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağlantılı riskler:** RSK-004, RSK-015
- **SoA durumu:** Uygulanabilir, Kısmen

## Uygulama tasarımı

PRC-003'e göre:
- **Yedekleme:** Bulut müşteri veri tabanlarında 15 dakikalık işlem günlüğü ve günlük tam yedek alınır, şifrelenir ve FKM'ye kopyalanır.
- **Geri yükleme testi:** Her ay rastgele bir müşteri yedeği izole ortamda geri yüklenip doğrulanır.

## Test amacı ve yöntemi

- **Amaç:** İşletim etkinliği ve RPO/RTO karşılanabilirliği.
- **Yöntem:**
  - **Belge inceleme:** Yedek iş raporu ve Kasım geri yükleme test kaydı.
  - **Yapılandırma kontrolü:** Şifreleme ve FKM kopyası.
  - **Yeniden uygulama:** Testi yapan kişi, FKM'deki kopyadan rastgele bir veri tabanının son yedek zamanını ve sağlama değerini kendisi doğruladı.
- **Örneklem:**
  - Son 30 günün tüm yedek işleri (1.320)
  - Kasım geri yükleme testi
  - FKM kopyası doğrulaması için 1 veri tabanı

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Son 30 günde yedek işi başarı oranı %99 veya üstü, başarısız işler aynı gün yeniden çalıştırılmış | KAN-015 | Uygun. 1.318/1.320 (%99,85). 2 başarısız iş (depolama zaman aşımı) aynı gün yeniden çalıştırılmış ve başarılı |
| 2 | Her bulut veri tabanında son işlem günlüğü yedeği 1 saatten eski değil (RPO) | KAN-015 | Uygun. Test anında 9/9 veri tabanında son yedek 15 dakikadan yeni |
| 3 | Yedekler şifreli | KAN-015 | Uygun. Yedek sisteminde şifreleme zorunlu, şifresiz iş tanımı yok |
| 4 | Kasım geri yükleme testi 4 saat içinde ve bütünlük doğrulamasıyla tamamlanmış | KAN-015 | Uygun. GYT-2611 (M04): 2 saat 50 dakika, kayıt sayısı ve sağlama değeri uyumlu, uygulama açıldı, veri test sonunda silindi |
| 5 | FKM sahasındaki kopya güncel ve bütün | KAN-015 | Uygun. M06'nın FKM kopyası 26.11.2026 02:00 yedeği, sağlama değeri birincil sahadakiyle aynı |
| 6 | Değiştirilemez kopya mevcut | KAN-016 | Kapsam dışı. Henüz devrede değil (RIP-004, Ocak 2027). Uygunsuzluk sayılmadı, planlı eylem |

## Değerlendirme

**Sonuç:** Etkili (uygulanan kısım için)

**Gerekçe:**
- **Yedekleme ve kopyalama:** Yedekleme, şifreleme ve FKM'ye kopyalama tasarlandığı gibi çalışıyor.
- **Geri yükleme:** Geri yüklemenin RTO içinde yapılabildiği kanıtlandı.
- **RPO:** 1 saatlik RPO taahhüdü teknik olarak karşılanıyor.
- **Açık kalan risk:** Fidye yazılımına karşı değiştirilemez kopya eksikliği RSK-004'te açık risk olarak duruyor ve RIP-004 ile takip ediliyor.

**Bulgu veya düzeltici faaliyet:** Yok.

**Takip:** Değiştirilemez kopya devreye alındıktan sonra Şubat 2027'de yeniden test edilecek.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 27.11.2026 |
| Gözden geçiren | Ece Tunalı (Barındırma ve Operasyon Müdürü, kontrol sahibi) | Uygun | 27.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 27.11.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 27.11.2026 | Test yapıldı ve onaylandı | Selin Aydın |
