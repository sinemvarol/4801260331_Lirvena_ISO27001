# Bilgi Güvenliği Risk Değerlendirme Metodolojisi

**Doküman kodu:** LRV-MET-001  
**Sürüm:** 1.0  
**Sahip:** BGYS Yöneticisi  
**Onaylayan:** Genel Müdür  
**Yayın tarihi:** 06.10.2026  
**Gözden geçirme tarihi:** 06.10.2027  
**ISO 27001 ilişkisi:** 6.1.2, 6.1.3 ve 8.2

## Amaç

Lirvena'da bilgi güvenliği risklerinin aynı yöntemle tanımlanmasını, analiz edilmesini, değerlendirilmesini ve kabul edilmesini sağlar. Aynı veriyle iki farklı değerlendiricinin aynı sonuca ulaşması (tekrarlanabilirlik) bu metodolojinin temel amacıdır.

## Kapsam ve roller

Metodoloji, BGYS kapsamındaki (DOC-002) tüm varlıklar ve süreçler için uygulanır.

| Rol | Görev |
|---|---|
| Kolaylaştırıcı: BGYS Yöneticisi | Atölyeleri düzenler, yöntemin doğru uygulandığını kontrol eder, risk kaydını tutar |
| Risk sahibi: ilgili birim müdürü | Riskin olasılık ve etkisini puanlar, işleme seçeneğini önerir, işleme planını yürütür |
| Varlık sahibi | Varlığın gizlilik, bütünlük ve kullanılabilirlik değerini belirler |
| Onay makamları | Aşağıdaki "Risk kabul kriterleri" bölümündeki yetki tablosuna göre |

## Risk değerlendirme adımları

1. **Varlık belirleme ve değerleme:** Varlık sahipleri, varlık envanterinde (REG-007) her varlığa 1–5 arası gizlilik (G), bütünlük (B) ve kullanılabilirlik (K) değeri verir.
2. **Risk tanımlama:** Atölyelerde aşağıdaki kalıpla senaryolar yazılır. Atölye girdileri şunlardır:
   - iç ve dış hususlar (DOC-003)
   - son 12 ayın olay kayıtları
   - sızma testi sonuçları
   - sektör tehdit bültenleri
3. **Analiz:** Olasılık ve etki aşağıdaki ölçeklerle puanlanır. Mevcut kontroller dikkate alınarak "doğal" risk bulunur. (Bu projede doğal risk, değerlendirme tarihindeki mevcut kontrollerle oluşan risk anlamında kullanılmıştır.)
4. **Değerlendirme:** Puan, risk seviyesine çevrilir ve kabul kriterleriyle karşılaştırılır.
5. **İşleme:** Kabul edilemeyen her risk için işleme seçeneği seçilir. Gerekli kontroller Ek A ile karşılaştırılarak belirlenir ve işleme planına (REG-008) yazılır. Planlanan kontroller sonrasında beklenen "artık risk" puanlanır.
6. **Onay:** Risk sahibi işleme planını onaylar. Artık risk, yetkili rol tarafından kabul edilir.

## Risk senaryosu formatı

> [Tehdit aktörü veya olay], [zafiyetten veya koşuldan] yararlanırsa, [varlık veya süreç] üzerinde [gizlilik, bütünlük veya kullanılabilirlik] etkisi oluşabilir.

Örnek: *Oltalama yoluyla bir destek çalışanının parolasını ele geçiren saldırgan, uzaktan destek hesaplarının ortak kullanılması ve MFA olmaması nedeniyle hastane sunucularına bağlanırsa, hasta verilerinin gizliliği ve bütünlüğü bozulabilir.*

## Olasılık ölçeği

Değerlendirme dönemi 12 aydır. Puan, iki ölçütten **yüksek olanı** alınarak verilir:
- beklenen sıklık
- Lirvena'daki veya sektördeki kanıt

| Puan | Tanım | Senaryoya özgü ölçülebilir açıklama |
|---|---|---|
| 1 | Çok düşük | 5 yılda bir veya daha seyrek beklenir; Lirvena'da hiç yaşanmadı, sektörde bilinen örneği çok nadir |
| 2 | Düşük | 2–5 yılda bir beklenir; sektörde örnekleri var ancak Lirvena'da yaşanmadı ve mevcut kontroller büyük ölçüde etkili |
| 3 | Orta | Yılda bir kez olası; Lirvena'da son 3 yılda en az bir kez yaşandı veya benzer firmalarda sık görülüyor |
| 4 | Yüksek | Yılda birkaç kez beklenir; Lirvena'da son 12 ayda yaşandı veya zafiyet bilinen ve kolay istismar edilebilir durumda |
| 5 | Çok yüksek | Ayda bir veya daha sık; tehdit sürekli maruz kalınan türden (ör. oltalama e-postası) ve kontrol yok ya da çok zayıf |

## Etki ölçeği

Etki, aşağıdaki boyutların **en yükseği** alınarak puanlanır. Finansal eşikler yaklaşık 180 milyon TL yıllık ciroya göre belirlenmiştir: 5 puan cironun yaklaşık %3'üne karşılık gelir.

| Puan | Tanım | Finansal | Operasyonel (hizmet) | Yasal ve sözleşmesel | Hasta verisi ve itibar |
|---|---|---|---|---|---|
| 1 | İhmal edilebilir | < 50 bin TL | Tek müşteride 1 saatten kısa kesinti | Etkisi yok | Hasta verisi etkilenmez; dışarıya yansımaz |
| 2 | Sınırlı | 50–250 bin TL | Tek müşteride 1–4 saat kesinti | Müşteri şikâyeti | Yalnız kurum içi bilgi etkilenir |
| 3 | Orta | 250 bin – 1 milyon TL | Birden fazla müşteride 4–8 saat kesinti veya acil serviste kâğıt sürece geçiş | Sözleşme cezası; Bakanlık sisteminde düzeltme gerektiren hatalı gönderim | 100'den az hasta kaydı kurum içinde yetkisiz kişilerce görülür |
| 4 | Ciddi | 1–5 milyon TL | 8–24 saat kesinti veya tek müşteride veri kaybı | Müşterinin KVKK Kuruluna ihlal bildirimi yapmasını gerektiren olay; Bakanlık uyarısı | 100–10.000 hasta kaydı etkilenir; yerel medya |
| 5 | Kritik | > 5 milyon TL | 24 saatten uzun kesinti veya birden çok hastanede hasta güvenliğini tehdit eden veri bütünlüğü bozulması | İdari para cezası, büyük müşteri kaybı, Siber Güvenlik Başkanlığı incelemesi | 10.000'den fazla hasta kaydı etkilenir; ulusal medya |

**Varlık değeriyle tutarlılık kuralı:** Etki puanı belirlenirken başlangıç noktası, etkilenen varlığın envanterdeki ilgili G, B veya K değeridir (senaryonun etkilediği boyutların en yükseği). Değerlendirici bu değeri en çok 1 puan düşürebilir veya yükseltebilir. Bunu yaptığında gerekçesini (ör. "erişim tek müşteriyle sınırlı", "felaket kurtarma sahası mevcut") risk kaydına yazmak zorundadır. Bu kural, aynı varlığa ait risklerin tutarlı puanlanmasını sağlar. Kural doğal etki için geçerlidir. Artık etkide daha büyük bir düşüş yazılabilir; ancak planlanan kontrolün etkiyi nasıl sınırladığı (ör. "disk şifreli olduğu için kayıp cihazdaki veri okunamaz") gerekçe sütununa yazılır.

## Risk hesabı ve seviyeleri

> Doğal veya artık risk puanı = Olasılık × Etki

| Puan | Seviye | Karar yetkisi |
|---|---|---|
| 1–4 | Düşük | Risk sahibi kabul edebilir |
| 5–9 | Orta | BGYS Yöneticisi kabul edebilir |
| 10–16 | Yüksek | İşleme zorunludur. İstisnai olarak Genel Müdür en çok 6 ay süreyle ve telafi edici kontrolle kabul edebilir |
| 17–25 | Kritik | Kabul edilemez. İşleme derhal başlar ve Yönetim Kurulu bilgilendirilir |

**Eşiklerin gerekçesi:**
- **Düşük:** 1–4 aralığı, etkisi en fazla "sınırlı" olan ya da çok seyrek görülen olayları kapsar. Bunlar birim düzeyinde yönetilebilir.
- **Yüksek:** 10 ve üzeri puan, ya en az "orta" etkinin sık görülmesini ya da "kritik" etkinin makul olasılığını gösterir. Bulut hizmetindeki SLA taahhütleri ve hasta verisinin özel nitelikli olması nedeniyle Lirvena bu düzeyde riskleri üst yönetim kararı olmadan taşımaz.
- **Kritik:** 17 ve üzeri, yalnız 4×5 veya 5×4 gibi hem olası hem ağır senaryolarda oluşur.

## Risk işleme seçenekleri

| Seçenek | Ne zaman seçilir | Örnek |
|---|---|---|
| **Azalt** | Olasılığı veya etkiyi düşürecek uygulanabilir bir kontrol varsa (varsayılan seçenek) | MFA, maskeleme, yedek testi |
| **Kaçın** | Riski doğuran faaliyetin iş için gerekli olmadığı veya güvenli bir alternatifi olduğu durumda | Taşınabilir belleklerle veri taşınmasının tamamen bırakılması |
| **Paylaş** | Riskin bir kısmı sözleşme, sigorta veya hizmet sağlayıcı aracılığıyla devredilebiliyorsa. Paylaşılan riskte hesap verebilirlik Lirvena'da kalır; bu nedenle genellikle azaltma ile birlikte kullanılır | Veri merkezi sözleşmesine enerji/soğutma yükümlülüğü ve tazminat maddesi |
| **Kabul** | Risk, kabul kriterlerinin içindeyse veya işleme maliyeti beklenen kayıptan açıkça yüksekse | Ofis internet bağlantısı için ikinci hat alınmaması |

## Risk kabul kriterleri

1. **Hedef artık risk:** Artık risk hedefi **9 ve altı** (Orta veya Düşük) seviyesidir.
2. **Kim, hangi seviyeye kadar:** Seviye tablosundaki karar yetkisine göre. Kabul, risk kaydının "Kabul_Kararı" sütununa onaylayan rol, ad ve tarihle yazılır.
3. **Süre:**
   - Düşük ve Orta düzey kabuller bir sonraki planlı gözden geçirmeye kadar geçerlidir.
   - Yüksek düzey istisnai kabuller en çok 6 ay geçerlidir ve süre sonunda yeniden karar gerekir.
4. **Kanıt:** Yüksek düzey istisnai kabul ile işleme yapılmadan kabul edilen riskler için imzalı risk kabul formu düzenlenir ve kanıt indeksine eklenir.
5. **Planlanan artık risk:** İşleme planı tamamlanmamış risklerde yazılan artık puan **hedeflenen** artık risktir. Plan tamamlandığında kontrol testi sonucuna göre teyit edilir veya yeniden puanlanır.

## Gözden geçirme tetikleyicileri

| Tür | Tetikleyici |
|---|---|
| Planlı | Risk seviyesine göre gözden geçirme aralığı: Kritik ve Yüksek 3 ay; Orta 6 ay; Düşük 12 ay. Tüm risk kaydı yılda bir kez baştan değerlendirilir |
| Plansız | Önemli bir bilgi güvenliği olayı |
| Plansız | Yeni bir müşteri modeli veya bulut müşteri sayısında %30'dan fazla artış |
| Plansız | Yeni kritik tedarikçi |
| Plansız | Kritik zafiyet duyurusu |
| Plansız | Bakanlık veya mevzuat değişikliği |
| Plansız | İç tetkik veya kontrol testi bulgusu |
| Plansız | Kapsam değişikliği |

Gözden geçirmeler 05_Isletim/02_Risk_Degerlendirme_Gozden_Gecirme_Kaydi.csv dosyasına kaydedilir.

## Onay

| Rol | Ad soyad | Karar | Tarih |
|---|---|---|---|
| Hazırlayan | Deniz Karaca (BGYS Yöneticisi) | Taslak | 29.09.2026 |
| Gözden geçiren | Ece Tunalı (Barındırma ve Operasyon Müdürü) | Uygun | 03.10.2026 |
| Onaylayan | Selim Akdağ (Genel Müdür) | Onay | 06.10.2026 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Değiştiren |
|---|---|---|---|
| 0.1 | 29.09.2026 | İlk taslak | Deniz Karaca |
| 1.0 | 06.10.2026 | Finansal eşikler ciroya göre güncellendi; onaylandı | Deniz Karaca |
