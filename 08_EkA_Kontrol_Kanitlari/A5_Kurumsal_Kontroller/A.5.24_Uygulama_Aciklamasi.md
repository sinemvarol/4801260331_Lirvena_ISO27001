# A.5.24 Uygulama Açıklaması: Olay Yönetimi Planlama ve Hazırlık

**Doküman kodu:** LRV-KUA-03  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi (Deniz Karaca)  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 03.12.2026  
**Gözden geçirme tarihi:** 03.12.2027 ve her Kritik/Yüksek olay sonrasında  
**ISO 27001 ilişkisi:** Ek A A.5.24 (A.5.25–A.5.28, A.6.8 ile birlikte)

## Kontrol bilgileri

| Alan | Değer |
|---|---|
| Kontrol ID | A.5.24 |
| Kuruluşa özgü ad | Olay müdahale prosedürü, olay ekibi, bildirim karar tablosu ve yıllık masa başı tatbikat |
| Kontrol sahibi | BGYS Yöneticisi |
| SoA durumu | Uygulanabilir, Uygulandı |
| Bağlı riskler | RSK-004 (fidye yazılımı), RSK-005 (veri ifşası) |
| Bağlı işleme planı | RIP-004 (tatbikat) |
| İlgili gereksinimler | GRK-03 (müşteriye 24 saat), GRK-08 (KVKK), GRK-10 (Siber Güvenlik Başkanlığı) |
| İlgili belgeler | PRC-004, PLN-001, REG-011 |

## Seçim dayanağı

- **Yasal:**
  - 7545 sayılı Kanun kapsamında siber olay ve zafiyetlerin gecikmeksizin bildirimi (GRK-10).
  - KVKK kapsamında ihlal yönetimi (GRK-08).
- **Sözleşme:** Müşteri veri işleme sözleşmelerinde 24 saatlik bildirim (GRK-03).
- **Risk:** Fidye yazılımı 9 bulut müşterisini aynı anda etkileyebilir (RSK-004). Hazırlıksız müdahale, kesintiyi ve bildirim gecikmesini büyütür.

## Uygulama

| Unsur | Lirvena'daki uygulama |
|---|---|
| Prosedür | PRC-004: bildirim kanalları, 4 seviyeli önceliklendirme, 7 adımlı müdahale, kanıt koruma, yasal ve sözleşmesel bildirim tablosu |
| Olay ekibi | Olay yöneticisi (BGYS Yöneticisi, yedeği Bilgi Güvenliği Uzmanı), teknik müdahale, Hukuk ve KVKK, müşteri iletişimi, Genel Müdür |
| Bildirim kararı | Her olayda müşteri, Siber Güvenlik Başkanlığı ve KVKK bildirim gerekliliği değerlendirilir. "Bildirim yapılmadı" kararı da gerekçesiyle kaydedilir |
| İletişim listesi | Otorite kanalları, müşteri veri sorumlusu irtibatları ve tedarikçi güvenlik adresleri; üç ayda bir doğrulanır |
| Tatbikat | Yılda en az bir masa başı tatbikat. İlki 19.11.2026, fidye yazılımı senaryosu |
| Üretilen kayıtlar | Olay kaydı (REG-011), tatbikat tutanağı (KAN-008), olay sonrası inceleme notları |

## Kanıtlar

| Kanıt | Dosya |
|---|---|
| KAN-008 Fidye yazılımı masa başı tatbikat tutanağı (19.11.2026) | KAN-008_Fidye_Yazilimi_Tatbikat_Tutanagi.md |
| Olay kaydı (OLY-001, OLY-002) | 05_Isletim/04_Olay_Kaydi.csv |

Kanıtlar **sentetiktir**.

## Etkinlik testi

- **Test formu:** A.5.24_Test_Formu.md (03.12.2026)
- **Sonuç:** **Etkili**
- **Gerçek olay doğrulaması:** Prosedür hem tatbikatta hem de Kasım ayındaki iki gerçek olayda uygulandı.

## Takip

- Kanıt zinciri formu 2027 Q1'de devreye alınacak (A.5.28).
- Mesai dışı nöbet planı 2027 Q1'de devreye alınacak (OPS-001).
- Sonraki tatbikat Kasım 2027'de yapılacak; senaryo tedarikçi kaynaklı veri ihlali olacak.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 28.11.2026 |
| Gözden geçiren | Leyla Sezer (Hukuk ve KVKK Sorumlusu) | Uygun | 02.12.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 03.12.2026 |
