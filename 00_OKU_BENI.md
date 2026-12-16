# ISO 27001 BGYS Projesi: Lirvena Sağlık Bilişim A.Ş.

**Ders:** Bilgi Güvenliği Yönetim Sistemleri / Bilgi Güvenliği Risk Yönetimi  
**Hazırlayan:** Sinem Varol  
**Öğrenci numarası:** 4801260331  
**Çalışma biçimi:** Bireysel  
**Temel kaynak:** TS ISO/IEC 27001:2022 ve ISO/IEC 27001:2022/Amd 1:2024  
**Sunum:** [4801260331_Lirvena_ISO27001_Sunum.pptx](4801260331_Lirvena_ISO27001_Sunum.pptx)

> **Hayali kuruluş beyanı.** Lirvena Sağlık Bilişim A.Ş. ve ürünü Lirvena HBYS, bu ders projesi için kurgulanmış hayali bir kuruluştur.
> - Kişi adları, müşteri kodları, tedarikçiler, rakamlar ve tüm kanıtlar uydurmadır; kanıtlar sentetiktir.
> - Depoda gerçek kişi verisi, parola, anahtar, IP adresi veya güvenlik açığı ayrıntısı yoktur.
> - Proje bir belgelendirme denetimi değildir. Lirvena'nın ISO 27001 sertifikalı olduğu veya standarda tam uyduğu iddia edilmez.
> - Standardın metni depoya kopyalanmamıştır.

## Senaryo özeti

| Konu | Senaryodaki durum |
|---|---|
| Kuruluş | Ankara'da 90 kişilik bir sağlık bilişim firması |
| Ürün | Hastane bilgi yönetim sistemi (HBYS) geliştirir |
| Müşteriler | 26 özel hastane ve poliklinik: 17'sinde ürün hastanenin kendi sunucularında çalışır, 9'una İstanbul'daki bir veri merkezinden bulut hizmeti verilir |
| KVKK rolü | Hasta verileri için veri işleyen |
| Bağlı mevzuat | KVKK, Kişisel Sağlık Verileri Hakkında Yönetmelik, Sağlık Bilgi Yönetim Sistemleri Hakkında Yönetmelik, 7545 sayılı Siber Güvenlik Kanunu |
| Zaman çizelgesi | Eylül 2026'da başlayan BGYS, Aralık 2026'daki ilk iç tetkik ve yönetimin gözden geçirmesiyle bir PUKÖ turunu tamamladı |
| Şu anki durum | İç tetkikten geçmiş, dış (belgelendirme) denetimine hazırlanan kuruluş. Hedef: 1. aşama Nisan 2027, 2. aşama Temmuz 2027 (09_Ekler/07) |

## Sayılarla proje

| Alan | Sayı | Dosya |
|---|---|---|
| İlgili taraf / gereksinim | 9 / 14 (iklimle ilgili 1) | 01_Kurulus_Baglami/03 |
| Varlık | 18 | 03_Planlama/02 |
| Risk | 19 (doğal: 1 Kritik, 13 Yüksek, 5 Orta) | 03_Planlama/03 |
| Risk işleme planı | 19 (16 azalt, 1 kaçın, 1 paylaş, 1 kabul) | 03_Planlama/04 |
| Uygulanabilirlik Bildirgesi | 93 kontrol, 92 uygulanabilir, 1 hariç (A.8.30) | 03_Planlama/05 |
| Ayrıntılı kontrol ve test | 12 (4/2/2/4). 11 etkili, 1 kısmen etkili (A.8.2) | 08_EkA_Kontrol_Kanitlari/03 |
| Kanıt | 33 kanıt kimliği | 08_EkA_Kontrol_Kanitlari/01 |
| Hedef / KPI | 4 / 6 | 03_Planlama/06, 06_Performans_Degerlendirme/01 |
| Olay / eğitim kaydı | 2 / 6 | 05_Isletim/04, 04_Destek/02 |
| İç tetkik | 1 tamamlandı (1 minör uygunsuzluk, 1 gözlem, 1 fırsat) | 06_Performans_Degerlendirme/03 |
| Yönetimin gözden geçirmesi | 1 (8 karar) | 06_Performans_Degerlendirme/04 |
| Belgelendirme hazırlığı | 1. aşamaya koşullu hazır, 9 açık kalem | 09_Ekler/07 |
| Düzeltici faaliyet / iyileştirme | 2 / 8 | 07_Iyilestirme |

## İzlenebilirlik zinciri

Her kayıt bir öncekine kimliğiyle bağlıdır. Sunumda anlatılan iki zincir:

```
Bağlam İH-03 → VAR-005 Uzaktan destek altyapısı → RSK-001 (4x5=20, Kritik)
  → RIP-001 PAM + MFA + kişiye özel hesap → A.8.2, A.8.5 (SoA)
  → KAN-002, KAN-003, KAN-023 → KTF-09 A.8.2 testi: KISMEN ETKİLİ
  → KPI-03 %93,6, KPI-05 %75 → DUF-001 (5 Neden) → WFL-002 v1.1 → YGG-003

OLY-002 hasta verili ekran görüntüsü → RSK-005 (4x4=16) → RIP-005 → A.8.10
  → KAN-028 → TET-001 BUL-001 (minör uygunsuzluk) → DUF-002 → OPS-001 v1.1 → kapatıldı
```

## Klasör yapısı

| Klasör | İçerik | ISO 27001 |
|---|---|---|
| `00_Dokuman_Envanteri.csv` | Tüm dosyaların kimlik, sahip, durum ve madde listesi | 7.5 |
| `01_Kurulus_Baglami` | Profil, iç/dış hususlar ve iklim, ilgili taraflar, kapsam, süreçler | 4 |
| `02_Liderlik` | Bilgi güvenliği politikası, RACI | 5 |
| `03_Planlama` | Risk metodolojisi, varlık, risk kaydı, işleme planı, SoA, hedefler, değişiklik planı | 6 |
| `04_Destek` | Kaynak ve yetkinlik, eğitim kaydı, iletişim planı, doküman kontrolü | 7 |
| `05_Isletim` | Operasyonel kontrol, risk gözden geçirme, olay prosedürü ve kaydı, iş sürekliliği, tedarikçiler | 8 |
| `06_Performans_Degerlendirme` | KPI'lar, iç tetkik programı ve raporu, yönetimin gözden geçirmesi | 9 |
| `07_Iyilestirme` | Uygunsuzluk ve düzeltici faaliyetler, sürekli iyileştirme | 10 |
| `08_EkA_Kontrol_Kanitlari` | Kanıt indeksi, 12 kontrolün uygulama açıklaması ve testi, sentetik kanıtlar | Ek A, 9.1 |
| `09_Ekler` | Terimler, toplantı tutanağı, değişiklik geçmişi, kaynakça, teslim kontrol listesi, tutarlılık aracı, belgelendirme hazırlık değerlendirmesi | 9.2, 9.3 |
| `10_Politika_Prosedur_Is_Akislari` | Konuya özgü politikalar, prosedürler, iş akışları, onay matrisi | 5.2, 7.5, 8.1 |

## Okuma sırası önerisi

1. `01_Kurulus_Baglami/01_Kurulus_Profili.md` ve `04_BGYS_Kapsami.md`
2. `03_Planlama/01_Risk_Degerlendirme_Metodolojisi.md`, ardından `03_Risk_Kaydi.csv` ve `05_Uygulanabilirlik_Bildirgesi.csv`
3. `08_EkA_Kontrol_Kanitlari/03_Ayrintili_Kontrol_Ozeti.md` ve `A8_Teknolojik_Kontroller/A.8.2_Test_Formu.md`
4. `06_Performans_Degerlendirme/03_Ic_Tetkik_Plani_ve_Raporu.md` ve `04_Yonetimin_Gozden_Gecirmesi.md`
5. `07_Iyilestirme/01_Uygunsuzluk_ve_Duzeltici_Faaliyet.csv`
6. `09_Ekler/07_Belgelendirme_Hazirlik_Degerlendirmesi.md`: tamamlanan PUKÖ turu ve dış denetime hazırlık

## Tutarlılık kontrolü

Depo kökünden şu komut çalıştırılır (yalnız Python standart kütüphanesi gerekir):

```
python3 09_Ekler/06_Kimlik_Tutarlilik_Kontrolu.py
```

Araç şunları kontrol eder:
- Tüm CSV'lerin sütun sayısı
- Varlık → risk → işleme planı → SoA → kanıt bağlantıları
- Risk puanlarının olasılık × etki ile, seviyelerin ve kabul yetkilerinin metodolojiyle tutarlılığı
- SoA'nın 93 kontrolü içermesi
- Kanıt dosya yolları ve başlık bağlantıları
- Ayrıntılı kontrol dağılımı
- Düzeltici faaliyet ve KPI kimlikleri
- Doküman envanteri
- Yer tutucular ve basit gizlilik taraması

Teslim sürümünde sonuç: **0 hata, 0 uyarı.**

## Dosya kuralları

- CSV dosyaları UTF-8 (BOM'lu) ve noktalı virgül ayraçlıdır. Excel'de doğrudan açılır. Alan içinde noktalı virgül kullanılmamıştır.
- Belgeler Markdown biçimindedir. İş akışı diyagramları Mermaid ile yazılmıştır ve GitHub'da görüntülenir.
- Doküman kodları `LRV-TÜR-NNN` biçimindedir. Kimlik önekleri `04_Destek/04_Dokumante_Edilmis_Bilgi_Proseduru.md` içinde tanımlıdır.

## Proje rolleri (öğrenci çalışması)

Çalışma bireyseldir. Ödevdeki roller aynı öğrenci tarafından, farklı aşamalarda üstlenilmiştir:

| Rol | Üstlenen | Çalışmadaki karşılığı |
|---|---|---|
| Proje sorumlusu | Sinem Varol (4801260331) | Takvim, sürüm ve teslim bütünlüğü (09_Ekler/03, 05) |
| BGYS yöneticisi | Sinem Varol (4801260331) | Madde eşleştirmesi, politika ve doküman kontrolü |
| Risk analisti | Sinem Varol (4801260331) | Varlık, metodoloji, risk kaydı ve işleme planı |
| Kontrol ve kanıt sorumlusu | Sinem Varol (4801260331) | SoA, 12 kontrol testi, kanıt indeksi |
| İç tetkikçi | Sinem Varol (4801260331) | Tetkik raporu, risk ve kontrol belgelerinden ayrı bir gözden geçirme turunda yazıldı. Senaryodaki tetkikçi BGYS'de görevi olmayan Kalite Yönetim Sorumlusudur, çıkar çatışması olan konular dış tetkikçiye verilmiştir (AUD-001) |

**Teslim sorumlusu ve gözden geçiren**

| Görev | Kişi | Nasıl yapıldı |
|---|---|---|
| Teslimin sorumlusu | Sinem Varol (4801260331) | Dosya ağacı, sürümler, doküman envanteri ve GitHub teslimi |
| Gözden geçiren | Sinem Varol (4801260331) | Belgeler yazıldıktan sonra ayrı bir gözden geçirme turunda: TOOL-001 kontrolü (0 hata, 0 uyarı), teslim kontrol listesi (09_Ekler/05) ve ödev gereklilikleriyle madde madde karşılaştırma, 16.12.2026 |

Çalışma bireysel olduğu için iki görevi aynı öğrenci üstlenmiştir. Gözden geçirmenin bağımsızlığı, yazım ve kontrolün ayrı turlarda yapılması ve otomatik kontrol aracıyla desteklenmiştir.

## Kaynaklar

Kaynakça ve yapay zekâ kullanım beyanı için: `09_Ekler/04_Kaynakca.md`
