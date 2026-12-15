# Kontrol Uygulama ve Etkinlik Testi: A.6.3

**Doküman kodu:** LRV-KTF-05  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** Genel Müdür (kontrol sahibi BGYS Yöneticisi olduğu için)  
**Yayın tarihi:** 10.12.2026  
**Gözden geçirme tarihi:** 10.12.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Farkındalık ve eğitim kontrolünün planlandığı gibi uygulanıp uygulanmadığını ve davranış değişikliğini ölçecek biçimde çalışıp çalışmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.6.3
- **Kuruluşa özgü kontrol adı:** Yıllık genel eğitim, role özel eğitimler ve üç aylık oltalama simülasyonu
- **Kontrol sahibi:** BGYS Yöneticisi (Deniz Karaca)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı). Eğitimlerde eğitmen değildir.
- **Bağlantılı riskler:** RSK-005, RSK-009
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **Genel eğitim:** Tüm çalışanlar yılda bir genel eğitim alır ve sınavı geçer.
- **Role özel eğitim:** Destek ve geliştirme ekipleri role özel eğitim alır.
- **Simülasyon:** Üç ayda bir oltalama simülasyonu yapılır, tıklayanlara geri bildirim eğitimi atanır.

## Test amacı ve yöntemi

- **Amaç:** Kasım-Aralık 2026 eğitim döngüsünün uygulanması ve ölçme mekanizmasının çalışması.
- **Yöntem:**
  - **Belge inceleme:** Eğitim kayıtları, sınav sonuçları ve simülasyon raporu.
  - **Karşılaştırma:** 09.12.2026 tarihli İK personel listesi (90 kişi) eğitim kaydıyla karşılaştırıldı.
  - **Sorgu:** Rastgele seçilen 5 destek çalışanına olay bildirim kanalı ve ekran görüntüsü kuralı soruldu.
- **Örneklem:**
  - Personel listesinin tamamı
  - Destek ekibinin tamamı (18)
  - Görüşme için 5 destek çalışanı

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | Personel listesindeki 90 kişinin tamamı EGT-001'i tamamlamış ve sınavı geçmiş | KAN-009 | Uygun. 90/90 (86 kişi Kasım oturumlarında, 4 kişi 09.12.2026 telafi oturumunda). İlk denemede 70 altında kalan 3 kişi ikinci denemede geçti |
| 2 | Destek ekibinin tamamı EGT-002 (KVKK ve maskeleme) ve EGT-005 (PAM) eğitimlerini almış | KAN-009 | Uygun. 18/18 ve 18/18 |
| 3 | Geliştirme ve test ekipleri EGT-003'ü almış | KAN-009 | 40/42. 2 kişi yıllık izinde, telafi 15.01.2027'ye planlı. Plan içinde olduğu için uygunsuzluk sayılmadı |
| 4 | Oltalama simülasyonu yapılmış, tıklayanların tamamına geri bildirim eğitimi atanmış ve tamamlanmış | KAN-010 | Uygun. Simülasyon 18.11.2026; 20 tıklayanın 20'si modülü tamamladı (EGT-004) |
| 5 | Görüşülen 5 destek çalışanı olay bildirim kanalını ve ekran görüntüsü maskeleme kuralını doğru anlatıyor | Görüşme notu (KAN-009 açıklama satırı) | Uygun. 5/5 doğru anlattı. 2'si OLY-002'yi örnek olarak verdi |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:**
- **Uygulama:** Eğitim kontrolü planlandığı gibi uygulanmış, katılım ve sınav sonuçları kayıt altında.
- **Telafi:** Eksik kalan katılımlar planlı telafiyle takip ediliyor.
- **Ölçme:** Kontrolün ölçme ayağı (simülasyon) çalışıyor. İlk ölçümde %22 tıklama oranı, %34 bildirim oranı elde edildi. Bu değerler HDF-02'nin başlangıç değeridir.
- **Kapsam notu:** Tıklama oranının yüksekliği kontrolün etkisizliği değil, başlangıç durumudur. Davranış hedefi (%8) 30.06.2027 için konmuştur.
- **Görüşmeler:** Görüşmeler kuralların bilindiğini gösteriyor.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 10.12.2026 |
| Gözden geçiren | Deniz Karaca (BGYS Yöneticisi, kontrol sahibi) | Uygun | 10.12.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 10.12.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 10.12.2026 | Test yapıldı ve onaylandı | Selin Aydın |
