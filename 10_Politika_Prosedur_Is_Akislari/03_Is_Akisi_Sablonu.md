# İş Akışı Başlığı

> **Boş form şablonu (LRV-TPL-WFL-001, sürüm 1.0).** Bu dosya, Lirvena'nın iş akışları için kullandığı boş formdur. Ders taslak paketindeki şablondan uyarlanmıştır. Köşeli parantezli alanlar yeni bir belge hazırlanırken o belgenin kopyasında doldurulur, bu dosyanın kendisi doldurulmaz.
>
> | Şablon bilgisi | Değer |
> |---|---|
> | Şablon kodu | LRV-TPL-WFL-001 |
> | Sahip | BGYS Yöneticisi (Deniz Karaca) |
> | Onaylayan | Genel Müdür (Selim Akdağ) |
> | Yayın tarihi | 16.12.2026 |
> | Doküman kontrolü | LRV-PRC-005 |
>
> **Doldurulmuş örnekler:** [WFL-001](WFL-001_Uzaktan_Destek_Erisim_Is_Akisi.md), [WFL-002](WFL-002_Ayrilis_Hesap_Kapatma_Is_Akisi.md).


**Doküman kodu:** LRV-WFL-[NNN]  
**Bağlı prosedür:** LRV-PRC-[NNN]  
**Yönetim sistemi:** BGYS  
**Süreç sahibi:** [Rol]  
**Sürüm:** 0.1 (ilk taslak)  
**Başlangıç tetikleyicisi:** [ ]  
**Bitiş koşulu:** [ ]

## Akış tablosu

| Adım | Rol | Faaliyet | Karar veya kontrol noktası | Evet ise | Hayır ise | Çıktı ve kanıt |
|---|---|---|---|---|---|---|
| 1 | [ ] | [ ] | [ ] | [Adım no] | [Adım no] | [ ] |

## Akış diyagramı

Aşağıdaki Mermaid taslağını iş akışına göre düzenleyin. Kullanılan platform Mermaid göstermiyorsa aynı akışı tabloyla teslim edin.

```mermaid
flowchart TD
    A[Başlangıç] --> B[İşlem adımı]
    B --> C{Karar noktası}
    C -- Evet --> D[Onay veya sonraki adım]
    C -- Hayır --> E[Düzeltme veya eskalasyon]
    E --> B
    D --> F[Bitiş ve kayıt]
```

## Kontrol ve görev ayrılığı

[Aynı kişinin başlatma, onaylama ve doğrulama görevlerini birlikte üstlenemeyeceği noktaları belirtin.]

## Kayıtlar

| Kayıt | Üretildiği adım | Sorumlu | Saklama yeri | Saklama süresi |
|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] |
