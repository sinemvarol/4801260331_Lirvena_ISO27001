# Ayrıntılı Kontrol Uygulamaları ve Test Sonuçları Özeti

**Doküman kodu:** LRV-DOC-011  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 10.12.2026  
**ISO 27001 ilişkisi:** Ek A, 6.1.3, 9.1

Bu tablo, Uygulanabilirlik Bildirgesinde (REG-002) seçilen 92 kontrolden ayrıntılı uygulama açıklaması ve etkinlik testi hazırlanan 12 kontrolü özetler. Kontroller en yüksek risklere göre seçilmiştir.

**Dağılım:**

| Grup | Kontrol sayısı | Önerilen alt sınır |
|---|---|---|
| Kurumsal | 4 | 4 |
| İnsan | 2 | 2 |
| Fiziksel | 2 | 2 |
| Teknolojik | 4 | 4 |

**Testlerin yürütülmesi:**
- Tüm testleri, kontrollerin işletiminde görevi olmayan Bilgi Güvenliği Uzmanı (Selin Aydın) yapmıştır.
- Kontrol sahibi BGYS Yöneticisi olan iki testi (A.5.24, A.6.3) Genel Müdür onaylamıştır.

## Özet tablo

| Kontrol | Kuruluşa özgü ad | Sahip | Bağlı riskler | SoA durumu | Test tarihi | Sonuç | Takip |
|---|---|---|---|---|---|---|---|
| [A.5.15](A5_Kurumsal_Kontroller/A.5.15_Test_Formu.md) | Rol-yetki matrisine dayalı erişim | BT Sistem Sorumlusu | RSK-001, RSK-007, RSK-019 | Uygulandı | 23.11.2026 | Etkili | Yok |
| [A.5.19](A5_Kurumsal_Kontroller/A.5.19_Test_Formu.md) | Kritik tedarikçi güvenlik değerlendirmesi | İK ve İdari İşler Müdürü | RSK-013, RSK-008 | Kısmen | 26.11.2026 | Etkili (değerlendirilen 4 tedarikçi) | Kalan 2 tedarikçi RIP-013 (Ocak 2027) |
| [A.5.24](A5_Kurumsal_Kontroller/A.5.24_Test_Formu.md) | Olay müdahale hazırlığı ve tatbikat | BGYS Yöneticisi | RSK-004, RSK-005 | Uygulandı | 03.12.2026 | Etkili | Mesai dışı nöbet 2027 Q1 |
| [A.5.34](A5_Kurumsal_Kontroller/A.5.34_Test_Formu.md) | Veri işleme sözleşmeleri ve envanter | Hukuk ve KVKK Sorumlusu | RSK-012, RSK-002 | Kısmen | 27.11.2026 | Etkili (imzalı 19 sözleşme) | 7 müşteri RIP-012 (Mart 2027) |
| [A.6.3](A6_Insan_Kontrolleri/A.6.3_Test_Formu.md) | Eğitim, farkındalık ve oltalama simülasyonu | BGYS Yöneticisi | RSK-005, RSK-009 | Uygulandı | 10.12.2026 | Etkili | HDF-02 (tıklama %22 → %8) |
| [A.6.6](A6_Insan_Kontrolleri/A.6.6_Test_Formu.md) | Gizlilik taahhütnameleri | İK ve İdari İşler Müdürü | RSK-005 | Uygulandı | 24.11.2026 | Etkili | Yok |
| [A.7.2](A7_Fiziksel_Kontroller/A.7.2_Test_Formu.md) | Kartlı giriş, ziyaretçi kaydı ve refakat | İK ve İdari İşler Müdürü | RSK-016 | Uygulandı | 25.11.2026 | Etkili | GZL-01 iyileştirme önerisi |
| [A.7.11](A7_Fiziksel_Kontroller/A.7.11_Test_Formu.md) | Veri merkezi enerji ve soğutma güvencesi (iklim) | Barındırma ve Operasyon Müdürü | RSK-008 | Kısmen | 26.11.2026 | Etkili (uygulanan kısım) | SLA ek maddesi RIP-008 (Mart 2027) |
| [A.8.2](A8_Teknolojik_Kontroller/A.8.2_Test_Formu.md) | Ayrıcalıklı erişim, PAM ve gözden geçirme | BT Sistem Sorumlusu | RSK-001, RSK-007 | Kısmen | 25.11.2026 | **Kısmen etkili** | **DUF-001** (ayrılış hesabı 9 gün geç kapatıldı), 2 sahipsiz servis hesabı anlık düzeltildi |
| [A.8.11](A8_Teknolojik_Kontroller/A.8.11_Test_Formu.md) | Test verisi için otomatik maskeleme | Kalite ve Test Lideri | RSK-002 | Uygulandı | 23.11.2026 | Etkili | Yok |
| [A.8.13](A8_Teknolojik_Kontroller/A.8.13_Test_Formu.md) | Yedekleme ve aylık geri yükleme testi | Barındırma ve Operasyon Müdürü | RSK-004, RSK-015 | Kısmen | 27.11.2026 | Etkili (uygulanan kısım) | Değiştirilemez kopya RIP-004 (Ocak 2027) |
| [A.8.28](A8_Teknolojik_Kontroller/A.8.28_Test_Formu.md) | Güvenli kodlama, iki onaylı inceleme, SAST/SCA | Ürün Geliştirme Müdürü | RSK-014, RSK-003 | Uygulandı | 26.11.2026 | Etkili | DAST ve kiracı testi A.8.29 (2027 Q1) |

## Sonuçların yorumu

- **Genel tablo:** 12 kontrolden 11'i test edilen kapsamda etkili, 1'i (A.8.2) kısmen etkili bulunmuştur.
- **Uygulanmamış kısımlar:** Dört kontrolde (A.5.19, A.5.34, A.7.11, A.8.13) henüz uygulanmamış kısımlar vardır. Bunlar işleme planının takviminde olduğu için uygunsuzluk sayılmamış, test kapsamının dışında tutulmuştur. Bu kontroller SoA'da da "Kısmen" olarak görünür.
- **A.8.2 bulgusu:** RSK-007 için devreye alınan ayrılış iş akışının (WFL-002) ilk ayında beklenen sonucu vermediğini göstermiştir. Kök neden analizi ve düzeltici faaliyet DUF-001 ile yürütülmektedir.
