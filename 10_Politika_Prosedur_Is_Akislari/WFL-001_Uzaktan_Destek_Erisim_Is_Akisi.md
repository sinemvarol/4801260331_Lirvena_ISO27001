# Uzaktan Destek Erişim Talebi İş Akışı

**Doküman kodu:** LRV-WFL-001  
**Bağlı prosedür:** PRC-002  
**Yönetim sistemi:** BGYS  
**Süreç sahibi:** Müşteri Destek Müdürü  
**Sürüm:** 1.0 (25.11.2026)  
**Başlangıç tetikleyicisi:** Yerinde kurulumlu bir müşteriden gelen ve sunucuya erişim gerektiren destek talebi  
**Bitiş koşulu:** PAM oturumu kapandı ve talebe işlem notu yazıldı

## Akış tablosu

| Adım | Rol | Faaliyet | Karar veya kontrol noktası | Evet ise | Hayır ise | Çıktı ve kanıt |
|---|---|---|---|---|---|---|
| 1 | Destek uzmanı | Talebi incele | Sunucuya erişim gerekli mi? | 2 | 9 | Talep kaydı |
| 2 | Destek uzmanı | Hasta hizmetinin durup durmadığını değerlendir | Acil durum mu (hasta hizmeti durdu)? | 4 | 3 | Talepte aciliyet işareti |
| 3 | Destek uzmanı ve müşteri onaylayıcısı | PAM'de erişim isteği aç, müşteri onayını bekle | Müşteri onayladı mı? | 5 | 9 | PAM onay kaydı |
| 4 | Destek uzmanı | Önceden onaylı 2 saatlik acil pencereyi kullan, müşteriyi aynı gün bilgilendir | PAM erişilebilir mi? | 5 | 8 | PAM kaydı, bilgilendirme e-postası |
| 5 | Destek uzmanı | Kişiye özel hesap ve MFA ile PAM üzerinden oturum aç | MFA başarılı mı? | 6 | 9 | PAM oturum kaydı |
| 6 | Destek uzmanı | Talebin gerektirdiği işlemi yap, hasta verisini en az düzeyde görüntüle | İş bitti mi veya pencere doldu mu? | 7 | 6 | Oturum kaydı |
| 7 | Destek uzmanı | Oturumu kapat, işlem notunu yaz | | 10 | | Kapalı talep |
| 8 | BGYS Yöneticisi | Acil erişim hesabının kullanımını onayla, olay kaydı aç | Onaylandı mı? | 6 | 9 | Olay kaydı (REG-011) |
| 9 | Destek uzmanı | Erişimsiz çözüm yolu ara veya müşteriye bilgi ver | | 10 | | Talep notu |
| 10 | Müşteri Destek Müdürü | Haftalık örneklem incelemesine dahil et | | Bitiş | | Haftalık inceleme kaydı |

## Akış diyagramı

```mermaid
flowchart TD
    A[Destek talebi] --> B{Sunucuya erişim gerekli mi?}
    B -- Hayır --> Z[Erişimsiz çözüm veya bilgilendirme]
    B -- Evet --> C{Hasta hizmeti durdu mu?}
    C -- Hayır --> D[PAM erişim isteği]
    D --> E{Müşteri onayı var mı?}
    E -- Hayır --> Z
    E -- Evet --> G[Kişiye özel hesap + MFA ile PAM oturumu]
    C -- Evet --> F{PAM erişilebilir mi?}
    F -- Evet --> F2[Önceden onaylı 2 saatlik acil pencere] --> G
    F -- Hayır --> H[BGYS Yöneticisi onayı ile acil erişim hesabı + olay kaydı]
    H --> I
    G --> I[İşlemi yap, veriyi en az düzeyde görüntüle]
    I --> J[Oturumu kapat, işlem notu yaz]
    J --> K[Haftalık örneklem incelemesi]
    Z --> K
```

## Kontrol ve görev ayrılığı

- Erişim isteğini açan destek uzmanı isteği onaylayamaz. Onay müşteri onaylayıcısındadır. Acil pencere de müşterinin önceden verdiği yazılı onaya dayanır.
- Acil erişim hesabının kullanımını destek ekibi dışında BGYS Yöneticisi onaylar.
- Haftalık örneklem incelemesini oturumu yürüten kişi değil Müşteri Destek Müdürü yapar.

## Kayıtlar

| Kayıt | Üretildiği adım | Sorumlu | Saklama yeri | Saklama süresi |
|---|---|---|---|---|
| Destek talebi ve işlem notu | 1, 7 | Destek uzmanı | Talep sistemi | 5 yıl |
| PAM erişim isteği ve müşteri onayı | 3, 4 | Destek uzmanı | PAM | 1 yıl |
| PAM oturum kaydı | 5, 6 | PAM (otomatik) | PAM (şifreli) | 1 yıl |
| Acil erişim olay kaydı | 8 | BGYS Yöneticisi | Olay kaydı (REG-011) | 5 yıl |
| Haftalık örneklem inceleme kaydı | 10 | Müşteri Destek Müdürü | Talep sistemi | 2 yıl |
