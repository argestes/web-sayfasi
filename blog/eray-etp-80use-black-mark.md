---
layout: default
reader_note: eray-etp-80use-black-mark
title: "Eray ETP-80USE: 8 bip, kesme hatası ve Black Mark çözümü"
permalink: /blog/eray-etp-80use-black-mark/
description: "Eray ETP-80USE üzerinde self-test, TCP 9100 ve ESC/POS ile hata ayıklama. POS Printer Test ile Black Mark modunu kapatarak ulaşılan çözüm."
---
# Eray ETP-80USE: 8 bip, kesme hatası ve Black Mark çözümü

4 Aralık 2026 · Yiğit Ünlü

Eray ETP-80USE fiş yazıcısı yazdırabiliyor, kâğıt ilerletebiliyor ve kesebiliyordu. Buna rağmen kesme işleminden veya fiziksel **FEED** düğmesine basıldıktan sonra hata durumuna geçiyordu. ERROR ışığı sabit yanıyor, sekiz biplik diziler tekrarlanıyordu.

Çözüm, Windows üzerindeki **POS Printer Test** yazılımını kullanmak oldu. İncelemenin odağı, açık görünen **Black Mark** modunu **Close Black Mark** işleviyle kapatmaktı. Yazılım kullanıldıktan sonra sorunun çözüldüğü bildirildi.

Bu yazı, sorun giderme konuşmasının GUI ile çözüme kadar olan bölümünü anlatıyor. Bir cihazdaki sonucu bütün ETP-80USE sürümleri için garanti olarak okumamak gerekiyor.

## Önce self-test: yazıcı kendisi hakkında ne söylüyor?

Self-test fişi, bilgisayardaki sürücü ayarlarından bağımsız bir başlangıç noktasıydı. Yazıcının kendi yapılandırmasını görmek, yalnızca işletim sistemindeki yazıcı kuyruğuna bakmaktan daha yararlıydı.

Konuşmadaki cihaz kaydında şu bilgiler yer alıyordu:

| Alan | Kayıtta geçen değer |
| --- | --- |
| Model | Eray ETP-80USE |
| Firmware | `N177x_3.14` |
| Firmware tarihi | `2016-05-19` |
| Ethernet modülü | `JK-E02` |
| Black Mark ayarı | `BMMode: Yes` |

En anlamlı satır `BMMode: Yes` oldu. Ancak bu satırı görmek, tek başına hatanın nedenini kanıtlamıyordu. Onu diğer belirtilerle birlikte değerlendirmek gerekiyordu.

Self-test için cihazın kendi prosedürü kullanılmalı. Bu kayıt, açılış sırasında uygulanacak düğme sırasını doğrulayacak ayrıntı içermediği için burada modele özel bir sıra vermiyorum.

## Ethernet ve TCP 9100: erişim ile sağlıklı çalışma farklı kontroller

Ağ tarafında hedef, yazıcının RAW TCP **9100** portuydu. Bu bağlantı üzerinden ESC/POS verisi göndermek, baskı yolunu işletim sistemi sürücüsünden ayrı incelemeyi sağlıyordu.

Aşağıdaki komut yalnızca bağlantı kontrolünü gösteren bir örnektir. `192.168.1.50` temsili bir özel ağ adresidir, bu vakadaki gerçek adres değildir:

```sh
nc -vz 192.168.1.50 9100
```

Portun açık olması, kesici veya kâğıt algılama ayarlarının doğru olduğunu göstermez. Bu vakada yazdırma, ilerletme ve kesmenin çalışabilmesi de bütün cihazın sağlıklı olduğu anlamına gelmedi. Sorun, işlem sonrasında girilen hata durumuydu.

## ESC/POS durum baytları nasıl okunmalı?

Bir bip dizisini yorumlamadan önce yazıcının durum yanıtlarına bakmak yararlı bir adımdır. ESC/POS tarafında `DLE EOT n`, gerçek zamanlı durum sorgusudur. Hexadecimal komut biçimi `10 04 n` şeklindedir.

| Sorgu | Hexadecimal komut | Sorgulanan durum |
| --- | --- | --- |
| `DLE EOT 1` | `10 04 01` | Yazıcı durumu |
| `DLE EOT 2` | `10 04 02` | Çevrimdışı olma nedeni |
| `DLE EOT 3` | `10 04 03` | Hata nedeni |
| `DLE EOT 4` | `10 04 04` | Rulo kâğıt sensörleri |

Bu eşleme [Epson’un ESC/POS DLE EOT referansında](https://download4.epson.biz/sec_pubs/pos/reference_en/escpos/dle_eot.html) açıklanıyor. Referans Epson modellerine aittir. Eray firmware’inin her biti aynı şekilde uyguladığını ayrıca doğrulamak gerekir.

Yanıt, sorgunun türüne göre yorumlanır. Aynı baytı bağlamından koparıp bir hata adına çevirmek doğru olmaz. Örneğin Epson’un hata nedeni yanıtında kesici hata biti için maske `0x08` değeridir. Bu, alınan baytın mutlaka `0x08` olacağı anlamına gelmez. Diğer durum ve sabit bitler de yanıtın içindedir.

**Kanıt sınırı:** Erişilebilen konuşma kaydında ham yanıt baytları bulunmuyor. Bu yüzden burada “cihazdan şu hex değerini okuduk” diye bir ölçüm tablosu vermiyorum. Yukarıdaki baytlar sorgu komutlarıdır, bu cihazdan alınmış yanıtlar değildir.

## Kesme işlemine odaklanmak neden yeterli değildi?

Kesme adımını baskıdan ayrı değerlendirmek, hata tetikleyicisini daraltmak için önemliydi. Konuşmada öne çıkan belirti, yazıcının kâğıdı kesebilmesine rağmen sonrasında hata durumuna geçmesiydi. Buradaki ayrım, **kesememek** ile **kestikten sonra hata vermek** arasındaydı.

Bu nedenle ilk adaylardan biri kesici olsa da “kesici mekanizması bozuk” sonucuna hemen varmak doğru değildi. Üstelik fiziksel FEED düğmesi de hatayı tetikleyebiliyordu. Bu ikinci gözlem, yalnızca bilgisayardan gönderilen kesme komutuna odaklanmayı yetersiz bırakıyordu.

Erişilebilen kayıtta bağımsız kesme denemesinin tam komut ve yanıt dökümü yok. Dolayısıyla burada tekrarlanmış bir laboratuvar testi veya belirli bir kesme komutu kanıtı iddia etmiyorum.

## Sekiz bip ve `BMMode: Yes`: güçlü aday, henüz kesin teşhis değil

Sekiz biplik tekrarlar belirgin bir gözlemdi. Ancak bu firmware için doğrulanmış bir bip tablosu olmadan “sekiz bip kesin olarak Black Mark hatasıdır” demek mümkün değildi.

Black Mark, işaretli kâğıtta konum bulmak için kullanılan algılama düzenidir. Çalışma hipotezi şuydu: Yazıcı Black Mark modunda işaret arıyor, kullanılan kâğıtta beklediği işareti bulamayınca ilerletme veya kesme çevrimi sonrasında hata durumuna giriyordu.

Bu açıklamayı destekleyen üç nokta vardı: `BMMode: Yes` kaydı, FEED işleminin de hatayı tetiklemesi ve Black Mark ayarına yönelik GUI müdahalesinden sonra gelen başarı bildirimi. Yine de bunlar, firmware’in iç hata nedenini doğrudan gösteren bir kayıt değildir.

## İşe yarayan adım: POS Printer Test ve Close Black Mark

Çözüm için Windows üzerindeki POS Printer Test kullanıldı. İlgili arayüz işlevi **Close Black Mark** idi. Amaç, cihazı Black Mark işareti arayan moddan çıkarmaktı.

Bu vaka için izlenen çözümün özü:

1. POS Printer Test içinde yazıcının bağlantısını seçmek.
2. Black Mark ayarına ait **Close Black Mark** işlevini kullanmak.
3. Baskı, ilerletme ve kesme davranışını yeniden kontrol etmek.

Konuşmadaki sonuç bildirimi açıktı: **“ok halloldu. direkt yazılımın kendisini kullandım”**. Bu, GUI ile sorunun çözüldüğünü doğrulayan kullanıcı bildirimidir. Her ekranın ve tıklamanın ayrı kaydı bulunmadığı için burada daha ayrıntılı bir menü yolu uydurmuyorum.

## Neyi biliyoruz, neyi ayrıca kontrol etmek gerekir?

| Konu | Kanıtın durumu |
| --- | --- |
| Kesme veya FEED sonrasında hata ve sekiz bip | Konuşmada bildirilen belirti |
| `BMMode: Yes` | Konuşmadaki cihaz yapılandırma kaydı |
| Black Mark aramasının hataya neden olması | Bulgularla desteklenen açıklama |
| POS Printer Test kullanıldıktan sonra çözüm | Kullanıcı tarafından doğrulandı |
| Çözüm sonrası self-test üzerinde `BMMode: No` | Erişilebilen kayıtta doğrulanmadı |
| Ayarın güç kesilip açıldıktan sonra korunması | Erişilebilen kayıtta doğrulanmadı |

Son kontrol olarak yeni self-test fişinde `BMMode: No` görülmesi ve yeniden başlatma sonrasında sorunun dönmemesi önerildi. Bunlar yapılmış ölçümler olarak kayda geçmedi.

Bu vakadan çıkan pratik ders, kesme sonrasında görülen bir hatayı doğrudan mekanik kesici arızası saymamak. Self-test yapılandırması, ağ erişimi, durum sorguları ve hatayı tetikleyen fiziksel işlemler birlikte değerlendirildiğinde, kâğıt algılama modu daha anlamlı bir aday oldu. Bu cihazda GUI üzerinden yapılan müdahale sorunu çözdü.
