# Kontrol Uygulama ve Etkinlik Testi: A.5.24

**Doküman kodu:** LRV-KTF-03  
**Sürüm:** 1.0  
**Sahip:** Bilgi Güvenliği Uzmanı  
**Onaylayan:** Genel Müdür (kontrol sahibi BGYS Yöneticisi olduğu için)  
**Yayın tarihi:** 03.12.2026  
**Gözden geçirme tarihi:** 03.12.2027  
**ISO 27001 ilişkisi:** Ek A ve 9.1

## Amaç

Olay yönetimi hazırlığının tatbikatta ve gerçek olaylarda tasarlandığı gibi çalışıp çalışmadığını, özellikle bildirim sürelerinin karşılanıp karşılanmadığını değerlendirir.

## Kontrol bilgileri

- **Kontrol ID:** A.5.24
- **Kuruluşa özgü kontrol adı:** Olay müdahale prosedürü, olay ekibi, bildirim karar tablosu ve yıllık tatbikat
- **Kontrol sahibi:** BGYS Yöneticisi (Deniz Karaca)
- **Testi yapan:** Selin Aydın (Bilgi Güvenliği Uzmanı)
- **Bağımsızlık notu:** Selin Aydın OLY-001'de müdahale sorumlusuydu. Bu nedenle OLY-001'e ilişkin adım (adım 4), BGYS'de görevi olmayan Kalite Yönetim Sorumlusu Hakan Uysal tarafından gözden geçirilmiştir.
- **Bağlantılı riskler:** RSK-004, RSK-005
- **SoA durumu:** Uygulanabilir, Uygulandı

## Uygulama tasarımı

- **Prosedür ve ekip:** PRC-004 onaylı ve yayımlı, olay ekibi atanmış.
- **Bildirim kararı:** Bildirim kararları gerekçeli kaydedilir.
- **Tatbikat:** Yılda bir tatbikat yapılır.

## Test amacı ve yöntemi

- **Amaç:** Tasarım uygunluğu ve işletim etkinliği.
- **Yöntem:**
  - **Belge inceleme:** Prosedür, tatbikat tutanağı ve olay kaydı.
  - **Yeniden uygulama:** OLY-002'de tespit ve müşteri bildirim zamanları arasındaki süre hesaplandı.
  - **Sorgu:** Olay ekibinden 2 kişiye rolleri soruldu.
- **Örneklem:**
  - 19.11.2026 tatbikatı
  - Kasım 2026'daki tüm olaylar (OLY-001, OLY-002)

## Test adımları

| Adım | Beklenen sonuç | Kanıt ID | Gerçek sonuç |
|---|---|---|---|
| 1 | PRC-004 onaylı, yayımlı ve olay ekibi rolleri atanmış | PRC-004 | Uygun. Sürüm 1.0, 05.11.2026. Roller ve yedekler tanımlı |
| 2 | Tatbikat yapılmış; roller, bildirim süreleri ve kurtarma sırası değerlendirilmiş; dersler kayda alınmış | KAN-008 | Uygun. 19.11.2026, 9 katılımcı. 2 ders kaydedildi ve ikisi de aynı gün veya PLN-001 v2.0 ile kapatıldı |
| 3 | İletişim listesi güncel | KAN-008 | Uygun. Tatbikatta Siber Güvenlik Başkanlığı kanalı bilgisinin eski olduğu görüldü ve aynı gün güncellendi. 03.12.2026 kontrolünde liste güncel |
| 4 | OLY-001'de sınıflandırma, sınırlandırma ve bildirim kararı prosedüre uygun ve gerekçeli | REG-011 | Uygun. Orta seviye. Parola 16 dakika içinde sıfırlandı. Bildirim yapılmaması kararı gerekçeli ve Genel Müdür onaylı (gözden geçiren: Hakan Uysal) |
| 5 | OLY-002'de kişisel veri içerdiği için en az Orta seviye, Hukuk ve KVKK Sorumlusu dahil, müşteriye 24 saat içinde bildirim | REG-011 | Uygun. Orta seviye. Hukuk dahil edildi. Tespit 27.11.2026 15:20, müşteri bildirimi 28.11.2026 11:00 (19 saat 40 dakika) |
| 6 | Kişisel veri içeren olayda olay sonrası inceleme 10 iş günü içinde yapılmış | REG-011 | Uygun. OLY-002 incelemesi 03.12.2026'da yapıldı (4 iş günü) |
| 7 | Olay ekibinden sorulan 2 kişi rolünü ve ilk adımlarını doğru anlatıyor | Görüşme notu (KAN-008 ek) | Uygun. 2/2 (Barındırma ve Operasyon Müdürü, Müşteri Destek Müdürü) |

## Değerlendirme

**Sonuç:** Etkili

**Gerekçe:**
- **Uygulama:** Prosedür hem tatbikatta hem iki gerçek olayda uygulandı.
- **Bildirim süreleri:** Müşteriye bildirim sözleşmedeki 24 saat içinde yapıldı.
- **Karar kaydı:** Bildirim yapılmayan olayda bile karar ve gerekçe kayda alındı.
- **Öğrenme:** Tatbikatın ortaya çıkardığı iletişim bilgisi eksikliği hemen giderildi. Bu, kontrolün öğrenme ayağının da çalıştığını gösteriyor.
- **Kapsam sınırı:** Mesai dışı yanıt kabiliyeti henüz test edilmedi. Nöbet planı 2027 Q1'de devreye girecek ve sonraki testte ele alınacak.

**Bulgu veya düzeltici faaliyet:** Yok.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Selin Aydın (Bilgi Güvenliği Uzmanı) | Taslak | 03.12.2026 |
| Gözden geçiren | Deniz Karaca (BGYS Yöneticisi, kontrol sahibi). Adım 4: Hakan Uysal | Uygun | 03.12.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 03.12.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 1.0 | 03.12.2026 | Test yapıldı ve onaylandı | Selin Aydın |
