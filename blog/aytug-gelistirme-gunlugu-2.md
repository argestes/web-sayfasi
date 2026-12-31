---
layout: default
reader_note: aytug-gelistirme-gunlugu-2
title: "Aytuğ’un geliştirme günlüğü #2: İnternet olmadan hayatta kalmak"
permalink: /blog/aytug-gelistirme-gunlugu-2/
description: "Aytuğ’un internet ve API kredisi olmadan çalışabilmesi için yaptığım yerel model denemeleri."
---
# Aytuğ’un geliştirme günlüğü #2: İnternet olmadan hayatta kalmak

30 Aralık 2026 · Yiğit Ünlü

Aytuğ’un internet kesildiğinde ya da API kredisi bittiğinde de çalışmaya devam edebilmesini istiyorum. Bu yüzden eski Android telefonunda, uzaktaki bir sunucuya ihtiyaç duymadan çalışan küçük bir yapay zekâ modeli deniyorum. Şimdilik amacım, bunun ne kadarının mümkün olduğunu görmek.

## İnternet olmadan ne yapabilir?

Önceki denemelerde kredim bittiğinde Aytuğ sessiz kalıyordu ya da yeniden kredi yüklememi istiyordu. Her denemeyi sürdürebilmek için dışarıdan bir hizmet satın almam gerekiyordu. Telefonun kendi gücüyle neler yapabileceğini keşfetmek bu yüzden ilgimi çekiyor.

## Aytuğ’la yaptığım denemeler

Bir ara Aytuğ’a Türkçe konuşmayı denedim. Söylediklerim ekrana yanlış geçti. Benim için mesele sadece yanlış yazması değildi; söylediğimden farklı bir şeyi öğrenmesi ya da hatırlaması da istemediğim bir durum.

Başka bir denemede telefonun ekranı durup dururken kapanmaya başladı. Aytuğ’un ekranı kendisi mi kapattığını merak ettim. Sonradan bunun Android’in normal ekran kapanma süresine denk geldiğini gördüm. Aytuğ’un yaptığına dair bir kanıt bulamadım.

Bu gözlemlerden yola çıkarak anlama, öğrenme ve empatiyle ilgili araştırma notlarımı Obsidian’da birbirine bağlamaya başladım. Henüz tamamlanmış bir özellikten değil, üzerinde düşündüğüm sorulardan söz ediyorum.

## Yerel model ve teknik denemeler

Telefon üzerinde çalıştırmak için Gemma 3 270M modelini deniyoruz. Önce Masabaşı ve Cep olmak üzere iki ayrı Android uygulama varyantıyla ilerlemiştim; şimdi kaynak kodda tek uygulamaya döndüm. Yerel ve çevrimiçi model seçenekleri üzerindeki çalışma sürüyor.

Küçük bir dil modeli, buluttaki modellere göre daha sınırlı hesaplama ve bağlam kapasitesine sahip. Gerçek cihazda ne kadar hızlı ve doğru çalıştığını henüz ölçmem gerekiyor.

Ayrı bir deney dalında otomatik testleri çalıştırdık ve ses kaydının yorumlanmasını denedik. Bu dalı ana uygulamaya birleştirmedim. Ekran kapanmasıyla ilgili Android kayıtları ise iki dakikalık ekran zaman aşımını gösteriyor.

Sırada yerel modelin yanıt süresini, yanıt kalitesini ve uzun süreli kullanımda kaynak tüketimini ölçmek var. Bunların sonucunda eski bir telefonda internet olmadan neleri yapabildiğini daha net görebileceğiz.

[İlk geliştirme günlüğü](/blog/aytug-gelistirme-gunlugu-1/)
