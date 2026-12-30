---
layout: default
title: "Aytuğ’un geliştirme günlüğü #2: İnternet olmadan çalışmak"
permalink: /blog/aytug-gelistirme-gunlugu-2/
description: "Aytuğ’un yerel model denemeleri, mobil uygulamanın sadeleşmesi ve sıradaki testler."
---
# Aytuğ’un geliştirme günlüğü #2: İnternet olmadan çalışmak

30 Aralık 2026 · Yiğit Ünlü

Dünkü çalışmanın ardından Aytuğ’u daha az maliyetle çalıştırmaya odaklandım. Eski bir Android telefonda mümkün olduğunca uzun süre deney yapabilmek istiyorum. Bunun için her denemede buluttaki büyük bir dil modeline ihtiyaç duyup duymadığımı sorguluyorum.

## Yerel model denemesi

Gemma 3 270M ile cihaz üzerinde dil modeli çalıştırmayı deniyoruz. Önce iki ayrı uygulama varyantıyla ilerlemiştim; şimdi kaynak kodda tek Android uygulamasına döndüm. Yerel ve çevrimiçi model seçenekleri üzerinde çalışmaya devam ediyorum.

Küçük bir modelin avantajı, internet bağlantısı ve API kredisi olmadan da çalışabilme ihtimali. Dezavantajı ise sınırlı bağlam kapasitesi ve yanıt kalitesi. Bu sürümün gerçek cihazdaki hızını, doğruluğunu ve uzun süreli kullanımını henüz ölçmem gerekiyor.

## Yapılan denemeler

- Türkçe konuşma tanıma denemelerinde yeterli doğruluk elde edemedim. Yanlış transkriptleri güvenilir veri kabul etmek istemiyorum.
- Ayrı bir deney dalında otomatik testler çalıştırıldı; ses kaydının yorumlanması da denendi. Bu dalı ana uygulamaya birleştirmedim.
- Telefonun ekranı iki dakika sonra kapanıyordu. Android kayıtlarında normal ekran zaman aşımı görüldü; bunu ajanın kendi başına verdiği bir karara bağlayacak kanıt bulamadım.

## Buradan sonra

Bir yandan da anlama, öğrenme ve empati kavramlarıyla ilgili araştırma notlarımı Obsidian’da bir bilgi grafına taşımaya başladım. Bunlar şimdilik üzerinde düşüneceğim sorular; tamamlanmış özellikler değil.

Bir sonraki aşamada yerel modelin performansını ölçmek ve sonuçları karşılaştırmak istiyorum. Küçük bir model eski bir telefonda neyi gerçekten yapabiliyor, neyi yapamıyor? Benim için şu anda en ilginç soru bu.

[İlk geliştirme günlüğü](/blog/aytug-gelistirme-gunlugu-1/)
