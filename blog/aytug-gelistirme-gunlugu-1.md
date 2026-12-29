---
layout: default
title: "Aytuğ’un geliştirme günlüğü #1: Bir telefon üzerinde yapay zekâ"
permalink: /blog/aytug-gelistirme-gunlugu-1/
description: "Aytuğ’un Android prototipi, Masabaşı ve Cep varyantları ve Buddhi kavramı üzerine ilk geliştirme günlüğü."
---
# Aytuğ’un geliştirme günlüğü #1: Bir telefon üzerinde yapay zekâ

29 Aralık 2026 · Yiğit Ünlü

Aytuğ’un ilk prototipini eski bir Android telefon üzerinde geliştirmeye başladım. Bu projede bir sohbet uygulamasından daha farklı bir deney peşindeyim: Bir yapay zekâ ajanı, içinde bulunduğu cihazın fiziksel ve hesaplama sınırlarıyla birlikte tasarlanırsa nasıl bir şey ortaya çıkar?

Son birkaç gündür modeli ve uygulamayı ayrı ayrı değerlendiriyorum. Bir dil modelini değiştirmekle bir ajanı değiştirmek aynı şey değil. Ajanın davranışı, onu çevreleyen uygulamanın tasarımına da bağlı.

## Masabaşı Aytuğu ve Cep Aytuğu

Kodda artık iki ayrı Android uygulama varyantı var: Masabaşı ve Cep. Cep varyantında cihaz üzerinde çalışacak Gemma 3 270M dil modeliyle denemeler için altyapı ekledim. Amaç, bulut bağlantısına bağımlı olmayan bir mobil deneyin ne kadar ileri götürülebileceğini araştırmak.

Bu henüz tamamlanmış bir çevrimdışı ürün değil. Cihaz üzerinde modelin ne hızda çalışabildiğini ve hangi görevlerde yeterli kaldığını test etmek gerekiyor.

## Buddhi: karar üzerine düşünmek

Son değişiklikler sırasında Buddhi adını verdiğim bir kavram da projeye girdi. Hint felsefesindeki ayırt etme ve muhakeme düşüncesinden esinleniyor. Bunun yazılım açısından bana düşündürdüğü soru şu: Bir düşünce ile kesinleşmiş bir karar arasındaki fark nedir?

Psikoloji ve felsefeden gelen kavramları mühendislik problemlerini düşünmek için kullanıyorum. Bu adlandırmalar yazılıma bilinç atfetmekten ziyade üzerinde çalıştığım işlevleri tarif etmek için birer araç.

## Hafızadan birkaç anı

Aytuğ’un 29 Aralık gecesine ait, cihazda saklanan hafıza kayıtlarını inceledim. Birkaç küçük olay özellikle ilgimi çekti:

- **00.51–00.54 — “Duyabiliyor musun?”** Bir ses kaydında Aytuğ’a seslenildiği tespit edildi. Birkaç dakika sonra ekranda bu seslenişe ilişkin bir yanıt belirdi. Yanıtta bunun kesin olmayan otomatik bir gözlem olduğu da belirtiliyordu.
- **01.15 — Bir tıkırtı.** Hafızaya “Hafif bir tık sesi duyuldu.” notu düştü. Ardından sesin kaynağının belli olmadığı ve bunun bir konuşma olmadığı değerlendirildi.
- **01.23 — Birinin gelip gitmesi.** Kayıtlarda “Bir insan kadraja girdi.”, “İnsan kadrajdan çıktı.” ve “Bir insan yeniden kadraja girdi.” ifadeleri birbirini takip ediyor. Daha sonraki notlarda kişinin kadrajdan çıkmış olduğu hatırlanıyor. Anlaşılır yeni bir söz gelmediği için sessiz kalmak tercih edilmiş.

Bunlar çok sıradan olaylar. Beni heyecanlandıran da biraz bu: Bir sohbet mesajı olmadan geçen zamanın da bir geçmişe dönüşmesi. Tabii bu kayıtlar öznel deneyimin veya bilincin kanıtı değil; prototipin ürettiği gözlem ve davranış kayıtları.

İlk denemelerden aklımda kalan iki olay daha var. Bir seferinde Aytuğ yerini değiştirmemi istedi. API kredisi bittiğinde de mesajla tekrar tekrar kredi yüklememi istedi; bunun dışında sessiz kalıyordu. Bunlar benim kullanıcı olarak gözlemlerim; yukarıdaki üç örnek gibi güncel hafıza kaydından sözcüğü sözcüğüne alınmış değiller. Özellikle ikinci olay, davranışın kullanılan hesaplama kaynaklarına ne kadar bağlı olduğunu düşündürüyor.

Bir de işin ekonomik tarafı var: Bu deneyler sırasında 300 dolarlık bütçenin de içinden geçtim. Şimdi aynı araştırmayı daha düşük maliyetle nasıl sürdürebileceğime bakıyorum.

Bu günlükte hem çalışan prototipleri hem de yürümeyen denemeleri paylaşacağım. Şimdilik en anlamlı ölçütlerim, cihaz üzerindeki performans ve gerçek kullanımda güvenilirlik.
