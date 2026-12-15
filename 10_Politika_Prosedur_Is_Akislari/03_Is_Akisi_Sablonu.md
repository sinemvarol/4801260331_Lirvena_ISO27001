# İş Akışı Başlığı

**Doküman kodu:** [WFL-XXX]  
**Bağlı prosedür:** [PRC-XXX]  
**Yönetim sistemi:** [BGYS / KYS-QMS / Entegre]  
**Süreç sahibi:** [Rol]  
**Sürüm:** [0.1]  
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
