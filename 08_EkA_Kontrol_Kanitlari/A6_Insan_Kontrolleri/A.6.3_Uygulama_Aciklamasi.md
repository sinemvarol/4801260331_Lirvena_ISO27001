# A.6.3 Uygulama Açıklaması: Bilgi Güvenliği Farkındalığı, Eğitim ve Öğretim

**Doküman kodu:** LRV-KUA-05  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi (Deniz Karaca)  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 10.12.2026  
**Gözden geçirme tarihi:** 10.12.2027  
**ISO 27001 ilişkisi:** Ek A A.6.3 ve Madde 7.2, 7.3

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.6.3 |
| Kuruluşa özgü ad | Yıllık genel eğitim, role özel eğitimler, üç aylık oltalama simülasyonu ve geri bildirim eğitimi |
| Kontrol sahibi | BGYS Yöneticisi (içerik), İK ve İdari İşler Müdürü (katılım takibi) |
| SoA durumu | Uygulanabilir, Uygulandı |
| Bağlı riskler | RSK-005 (destek personelinin veri paylaşımı), RSK-009 (oltalama) |
| Bağlı işleme planları ve hedef | RIP-005, RIP-009, HDF-02 |
| İlgili belgeler | DOC-006, REG-012, REG-013 |

## Seçim dayanağı

- **Risk:**
  - Son 12 ayda 3 destek talebinde hasta verili ekran görüntüsü tespit edildi (RSK-005).
  - Haftada ortalama 40 oltalama e-postası filtreye takılıyor (RSK-009).

  İki risk de insan davranışına bağlıdır ve teknik kontroller tek başına yeterli değildir.
- **İlgili taraf:** Çalışanlar açık ve uygulanabilir kurallar ile eğitim bekler (GRK-12). Müşteriler, sistemlerine erişen personelin bilinçli olmasını bekler (GRK-04).

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Genel eğitim | Tüm çalışanlara yılda bir, yeni çalışanlara ilk iş haftasında: politika, olay bildirimi, oltalama, kabul edilebilir kullanım. Sınav geçme puanı 70 |
| Role özel eğitim | Destek: KVKK ve ekran görüntüsü maskeleme, PAM kullanımı. Geliştirme ve test: güvenli kodlama. İç tetkikçi: ISO 27001 iç tetkik |
| Oltalama simülasyonu | Üç ayda bir tüm çalışanlara. Tıklayanlara 15 dakikalık geri bildirim modülü otomatik atanır. Bildirenler bültende anılır |
| Sürekli farkındalık | Aylık bülten (ILT-010), üç aylık olay bildirimi hatırlatması (ILT-002), olay sonrası hedefli hatırlatmalar |
| Sorumlular | İçerik ve eğitmen: BGYS Yöneticisi ve konu uzmanları. Katılım takibi: İK. Simülasyon: BT Sistem Sorumlusu |
| Üretilen kayıtlar | Eğitim kaydı (REG-012), birim bazlı katılım ve sınav sonuçları (KAN-009), simülasyon raporu (KAN-010) |
| Ölçüm | Eğitim tamamlama oranı (hedef %100), KPI-02 oltalama tıklama oranı (hedef %8 veya altı, HDF-02) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-009 Eğitim katılım ve sınav sonuç kaydı (birim bazlı) | KAN-009_Egitim_Katilim_Kaydi.csv |
| KAN-010 Oltalama simülasyonu sonuç raporu (18.11.2026) | KAN-010_Oltalama_Simulasyonu_Raporu.md |

Kanıtlar **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.6.3_Test_Formu.md (10.12.2026)
- **Sonuç:** **Etkili**
- **Davranış sonucu:** İlk simülasyonda tıklama oranı %22'dir. Bu değer HDF-02 ile izlenmektedir. Kontrol bu sonucu ölçmek ve iyileştirmek için tasarlanmıştır.

## Takip

- İkinci simülasyon Şubat 2027'de yapılacak; tıklama oranı ilk ölçümle karşılaştırılacak.
- EGT-003'ü kaçıran 2 kişi için telafi oturumu 15.01.2027'de yapılacak.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 01.12.2026 |
| Gözden geçiren | Zeynep Koral (İK ve İdari İşler Müdürü) | Uygun | 09.12.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 10.12.2026 |
