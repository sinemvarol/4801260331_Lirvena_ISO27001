# Ayrılış Hesap Kapatma İş Akışı

**Doküman kodu:** LRV-WFL-002  
**Bağlı prosedür:** PRC-006  
**Yönetim sistemi:** Entegre (BGYS ve İK)  
**Süreç sahibi:** İK ve İdari İşler Müdürü  
**Sürüm:** 1.1 (07.12.2026, DUF-001)  
**Başlangıç tetikleyicisi:** İstifa, fesih veya sözleşme bitişiyle ayrılış tarihinin kesinleşmesi  
**Bitiş koşulu:** Tüm hesaplar kapatıldı, varlıklar iade alındı, talep sistemindeki ayrılış görevi kapatıldı

> **Sürüm 1.1'deki değişiklik:** Sürüm 1.0'da İK bildirimi ortak bir BT e-posta kutusuna gidiyordu. Kasım 2026'da bir bildirim okunmadan kaldı ve bir hesap 9 gün geç kapatıldı (A.8.2 testi, DUF-001). Sürüm 1.1'de bildirim, talep sisteminde BT Sistem Sorumlusuna atanmış, son tarihli ve eskalasyonlu bir göreve dönüştürüldü. Ayrıca haftalık bir karşılaştırma kontrolü eklendi.

## Akış tablosu

| Adım | Rol | Faaliyet | Karar veya kontrol noktası | Evet ise | Hayır ise | Çıktı ve kanıt |
|---|---|---|---|---|---|---|
| 1 | İK | Talep sisteminde "Ayrılış" formunu doldur (son iş günü, birim, rol) | Ani fesih mi? | 7 | 2 | Ayrılış formu |
| 2 | Talep sistemi (otomatik) | BT Sistem Sorumlusuna atanmış, son tarihi son iş günü olan "Hesap kapatma" görevini aç, birim müdürüne kontrol listesi görevi aç | | 3 | | Talep kaydı |
| 3 | BT Sistem Sorumlusu | Görevi teslim aldığını 1 iş günü içinde onayla | Onaylandı mı? | 4 | 3a | Görev onay kaydı |
| 3a | Talep sistemi (otomatik) | Onaylanmamış görevi BGYS Yöneticisine eskale et | | 3 | | Eskalasyon kaydı |
| 4 | Birim müdürü | Ayrılanın erişebildiği sistemleri kontrol listesinde işaretle | | 5 | | Ayrılış kontrol listesi |
| 5 | Talep sistemi (otomatik) | Son iş günü 15:00'te BT'ye hatırlatma gönder | | 6 | | Hatırlatma kaydı |
| 6 | BT Sistem Sorumlusu | Son iş günü mesai bitiminde hesapları kapat: dizin, VPN, PAM, kod deposu, barındırma panelleri, talep sistemi, e-posta (yönlendirme ile), SaaS uygulamaları. Görevi kapat | Görev son iş günü içinde kapandı mı? | 8 | 6a | KAN-023 kapatma kaydı |
| 6a | Talep sistemi (otomatik) | Görev ertesi iş günü 09:00'da açıksa BGYS Yöneticisine eskale et, olay kaydı aç | | 6 | | Eskalasyon ve olay kaydı |
| 7 | BT Sistem Sorumlusu | Ani fesihte hesapları derhal kapat, ardından İK fesih bildirimini yapsın | | 8 | | KAN-023 |
| 8 | İK ve BT | Dizüstü, kart, MFA aracı ve belgeleri teslim al, gizlilik hatırlatmasını imzalat | İade tamam mı? | 9 | 8a | İade tutanağı |
| 8a | İK ve birim müdürü | Eksik iadeyi takip et, 5 iş günü içinde tamamlanmazsa BGYS Yöneticisine bildir | | 8 | | Takip notu |
| 9 | İK | Ayrılış görevini kapat | | Bitiş | | Kapalı talep |
| K | BT Sistem Sorumlusu (her pazartesi, akıştan bağımsız) | Dizindeki etkin hesapları İK personel listesiyle karşılaştıran betiği çalıştır, farkları BGYS Yöneticisine raporla | Fark var mı? | Olay kaydı ve hesap kapatma | Kayıt | Haftalık karşılaştırma raporu |

## Akış diyagramı

```mermaid
flowchart TD
    A[Ayrılış kesinleşti] --> B[İK talep sisteminde Ayrılış formu]
    B --> C{Ani fesih mi?}
    C -- Evet --> F[BT hesapları derhal kapatır]
    C -- Hayır --> D[Sistem BT'ye son tarihli görev açar]
    D --> D2{BT 1 iş günü içinde onayladı mı?}
    D2 -- Hayır --> D3[BGYS Yöneticisine eskalasyon] --> D2
    D2 -- Evet --> E[Birim müdürü sistem kontrol listesini işaretler]
    E --> G[Son iş günü 15:00 otomatik hatırlatma]
    G --> H[BT tüm hesapları kapatır, görevi kapatır]
    H --> I{Görev son iş günü kapandı mı?}
    I -- Hayır --> I2[Ertesi gün 09:00 eskalasyon ve olay kaydı] --> H
    I -- Evet --> J
    F --> J[Dizüstü, kart, MFA aracı iadesi ve gizlilik hatırlatması]
    J --> K{İade tamam mı?}
    K -- Hayır --> L[5 iş günü takip] --> K
    K -- Evet --> M[Ayrılış görevi kapatılır]
    W[Her pazartesi: dizin ve İK listesi karşılaştırması] -.-> X{Fark var mı?}
    X -- Evet --> Y[Olay kaydı ve hesap kapatma]
```

## Kontrol ve görev ayrılığı

- **Kapatma ve kapsam:** Hesap kapatmayı BT yapar. Kapatılan sistemlerin tamlığı birim müdürünün işaretlediği kontrol listesiyle karşılaştırılır.
- **Eskalasyon:** Görevin teslim alınmaması ve süresinde kapatılmaması BT dışındaki bir role (BGYS Yöneticisi) otomatik eskale edilir. Böylece tek bir kişinin gözden kaçırması sessiz kalmaz.
- **Bağımsız kontroller:** Haftalık karşılaştırma ve üç aylık erişim gözden geçirmesi (KAN-002), bu akışta gözden kaçan hesapları yakalayan iki bağımsız kontroldür.
- **BT personelinin ayrılışı:** BT personelinin kendi ayrılışında hesap kapatmayı diğer BT personeli veya BGYS Yöneticisi yapar.

## Kayıtlar

| Kayıt | Üretildiği adım | Sorumlu | Saklama yeri | Saklama süresi |
|---|---|---|---|---|
| Ayrılış formu ve talep kaydı | 1, 2, 9 | İK | Talep sistemi | Ayrılıştan sonra 10 yıl |
| Görev onayı, hatırlatma ve eskalasyon kayıtları | 3, 3a, 5, 6a | Talep sistemi (otomatik) | Talep sistemi | 5 yıl |
| Ayrılış kontrol listesi ve kapatma kaydı | 4, 6, 7 | BT Sistem Sorumlusu | Talep sistemi (KAN-023) | 5 yıl |
| İade tutanağı ve gizlilik hatırlatması | 8 | İK | İK arşivi | Ayrılıştan sonra 10 yıl |
| Haftalık karşılaştırma raporu | K | BT Sistem Sorumlusu | Belge deposu | 2 yıl |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Hazırlayan | Onaylayan |
|---|---|---|---|---|
| 1.0 | 01.11.2026 | İlk yayın (RIP-007) | Zeynep Koral | Zeynep Koral |
| 1.1 | 07.12.2026 | E-posta bildirimi talep sistemi görevine çevrildi, teslim onayı, hatırlatma, eskalasyon ve haftalık karşılaştırma eklendi (DUF-001) | Zeynep Koral ve Kaan Öztürk | Zeynep Koral, BGYS Yöneticisi bilgisiyle |
