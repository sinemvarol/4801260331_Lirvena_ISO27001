# A.7.2 Uygulama Açıklaması: Fiziksel Giriş

**Doküman kodu:** LRV-KUA-07  
**Sürüm:** 1.0  
**Sahip:** İK ve İdari İşler Müdürü (Zeynep Koral)  
**Onaylayan:** BGYS Yöneticisi  
**Yayın tarihi:** 25.11.2026  
**Gözden geçirme tarihi:** 25.11.2027  
**ISO 27001 ilişkisi:** Ek A A.7.2 (A.7.1, A.7.3 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.7.2 |
| Kuruluşa özgü ad | Ofise kartlı giriş, ziyaretçi kaydı ve refakat kuralı; veri merkezi kabinlerine iş emriyle giriş |
| Kontrol sahibi | İK ve İdari İşler Müdürü (ofis); Barındırma ve Operasyon Müdürü (veri merkezi kabinleri) |
| SoA durumu | Uygulanabilir, Uygulandı |
| Bağlı risk | RSK-016 (Orta, 6 → hedef Düşük, 3) |
| Bağlı işleme planı | RIP-016 |

## Seçim dayanağı

- **Risk:** Ziyaretçi kaydının düzensiz olması ve ağ dolabının kilitsiz olması yetkisiz kişinin ağ dolabına veya gizli belgelere ulaşmasına yol açabilir (RSK-016).
- **İş ihtiyacı:** Ofiste basılı müşteri sözleşmeleri ve personel dosyaları bulunur. Veri merkezi kabinlerinde hasta verisi taşıyan donanım vardır.
- **Seviye notu:** Riskin seviyesi Orta olsa da kontrol düşük maliyetli olduğu ve sözleşmelerdeki fiziksel güvenlik beklentisini (GRK-04) karşıladığı için ayrıntılı test kapsamına alınmıştır.

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Çalışan girişi | Kişiye özel kartla. Kart ayrılışta iade alınır (WFL-002). Kapı 30 saniyeden uzun açık kalırsa alarm verir |
| Ziyaretçiler | Resepsiyonda kimlik görülerek kayıt defterine işlenir, ziyaretçi kartı verilir. Ziyaretçi ofis içinde bir çalışan tarafından refakat edilir. Refakatçi kayıtta imza atar. Çıkışta kart geri alınır |
| Ağ dolabı ve arşiv | Kilitli. Anahtarlar BT Sistem Sorumlusu ve İK ve İdari İşler Müdüründe, anahtar teslim kaydı tutulur |
| Veri merkezi | Kabinlere giriş yalnız önceden bildirilen iş emriyle ve en az iki Lirvena personeliyle. Bina girişi sağlayıcı kontrolünde (OPS-001) |
| Sıklık | Sürekli. Ziyaretçi kayıtları ve kapı alarmları aylık İK ve İdari İşler Müdürünce gözden geçirilir |
| Üretilen kayıtlar | Kartlı giriş kayıtları, ziyaretçi defteri, anahtar teslim kaydı, veri merkezi iş emirleri (KAN-012) |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-012 Kartlı giriş kayıt özeti ve ziyaretçi kayıt örneklemi | KAN-012_Giris_ve_Ziyaretci_Kaydi_Orneklemi.csv |

Kanıt **sentetiktir**, ziyaretçi bilgileri anonimleştirilmiştir.

## Etkinlik testi

- **Test formu:** A.7.2_Test_Formu.md (25.11.2026)
- **Sonuç:** **Etkili**
- **Gözlem:** 1 kayıtta refakatçi imzası eksik.

## Takip

- **Gözlem:** Ziyaretçi kaydının elektronik sisteme taşınması ve refakatçi onayının zorunlu alan yapılması iyileştirme önerisi olarak sürekli iyileştirme kaydına aktarılacak.
- **Yeniden test:** 25.11.2027.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Zeynep Koral (İK ve İdari İşler Müdürü) | Taslak | 18.11.2026 |
| Gözden geçiren | Selin Aydın (Bilgi Güvenliği Uzmanı) | Uygun | 24.11.2026 |
| Onaylayan | Deniz Karaca (BGYS Yöneticisi) | Onay | 25.11.2026 |
