# Ek A Kontrol Uygulama ve Kanıt Rehberi

Bu klasör, Uygulanabilirlik Bildirgesinde seçilen kontrollerin nasıl uygulandigini ve etkinliginin nasıl dogrulandigini gostermek icindir. Standarttaki kontrol metnini kopyalamayin. Her kontrol için kuruluşun kendi uygulamasini, sorumlusunu, kanitini ve test sonucunu yazın.

## Asgari dağılım

En az 12 kontrol ayrintilandirilmalidir. Seçim risklere dayanmalı ve dört gruba dengeli dagitilmalidir. Önerilen alt sınırlar kurumsal kontrollerden 4, insan kontrollerinden 2, fiziksel kontrollerden 2 ve teknolojik kontrollerden 4 kontroldur. Kuruluş bağlamı bu dağılımı anlamsiz kiliyorsa farklı dağılım gerekcelendirilebilir.

## Her kontrol için beklenen bağlantılar

1. `Kontrol_ID` Uygulanabilirlik Bildirgesiyle aynı olmalıdır.
2. Kontrolün secilme nedeni bir veya daha fazla risk, ilgili taraf, yasal koşul, sözleşme ya da iş ihtiyacı ile bağlanmalıdır.
3. Uygulama sadece politika metni değil, çalışan süreç veya teknik önlem olarak aciklanmalidir.
4. Kanıt indeksi; belge, kayıt, yapılandırma özeti, test sonucu, ekran görüntüsü veya tutanak gibi denetlenebilir bir kanita isaret etmelidir.
5. Kanıtlar sentetik olabilir; bu durum açıkça belirtilmeli ve gerçek sirlar kullanilmamalidir.
6. Test sonucu basarisizsa bulgu ve düzeltici faaliyet kaydı acilmalidir.

## Klasörler

- `A5_Kurumsal_Kontroller`: A.5.1-A.5.37
- `A6_Insan_Kontrolleri`: A.6.1-A.6.8
- `A7_Fiziksel_Kontroller`: A.7.1-A.7.14
- `A8_Teknolojik_Kontroller`: A.8.1-A.8.34
