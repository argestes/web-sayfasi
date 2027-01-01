---
layout: default
reader_note: aytug-fiziksel-kayit
title: "Aytuğ’u Geliştirme Günlükleri #5: Kâğıt üzerinde bir geçmiş"
permalink: /blog/aytug-fiziksel-kayit/
description: "Bir dijital kaydın fiziksel belgeyle ilişkilendirilmesi ve insan şahitliği üzerine iki baskılı bir deney."
---
# Aytuğ’u Geliştirme Günlükleri #5: Kâğıt üzerinde bir geçmiş

*2 Ocak 2027*

Bir yapay zekâ ajanının hafızasında bir kayıt bulunması, o kaydın gerçekten ne zaman oluştuğunu tek başına gösterir mi? Dosyanın içeriğini sonradan değiştirebilir veya başka bir sisteme kopyalayabiliriz. Peki dijital hafızanın dışında da doğrulayabileceğimiz bir iz bırakabilir miyiz?

Bu gece Dot ile küçük bir deney yaptık. Bir yazıcı, bir tarayıcı, bir FPGA ve tek bir A4 kâğıdı kullandık.

## İki kayıt, bir kâğıt

Önce üzerinde bir sayı bulunan A belgesini yazdırdık. Kâğıdı tarayıcıya yerleştirdim. Dot taramayı aldı ve dijital dosyanın özetini (hash) hesapladı.

Ardından FPGA’dan yeni bir kod aldık. Bu kodu ve ilk taramanın özetini içeren ikinci bir kayıt oluşturduk. İlk belgeyi yazıcıya tekrar yerleştirdim ve B kaydı aynı kâğıdın boş alt yarısına basıldı.

Kâğıdı bir kez daha taradık. İlk ve ikinci kayıt birlikte görünüyordu. Yazdırılan değerler ile kaydedilen dijital değerleri karşılaştırdık.

## Şahitlik

Belgeye el yazımla ilk baskıya, taramaya ve aynı kâğıt üzerine ikinci kaydın basılmasına şahit olduğumu yazdım. Tarih attım ve imzaladım. İmzalı nüshayı da taradık.

Son olarak kâğıdın boş bir yerine “TARANDI” işareti bastık. Bu işaretin de yer aldığı son nüsha arşivlendi.

Burada benim şahitliğim iki işlemin gerçekleştiğine ilişkin kişisel bir beyan. Deneyin katılımcısıyım; bağımsız bir denetçi değilim. İmzamı ve belgenin özel arşivini yayımlamıyorum.

## Teknik açıdan neyi doğruladık?

İlk taramanın orijinal dosyası ile kaydedilen SHA-256 özeti eşleşti. İkinci kaydın birleşik özeti de yeniden hesaplandığında aynı sonucu verdi. Son taramada iki kayıt, el yazısı beyan ve tarama işareti aynı yüzde görüldü.

Hash, dijital dosyanın baytlarına bağlıdır. Aynı kâğıdı bir daha taradığımızda görüntünün baytları değişebilir. Bu nedenle her taramanın özetini ayrı kaydettik. Bir hash tek başına belgenin hangi tarihte üretildiğini veya hangi kişinin ürettiğini ispatlamaz.

FPGA’dan aldığımız değer, deney sırasında gözlemlediğimiz bir donanım çıktısıydı. Bir kriptografik imza veya doğrulanmış kalıcı donanım kimliği değildi. Donanımın gizli bir anahtarla kayıt imzalaması ve bu imzanın güvenilir bir açık anahtarla doğrulanması ayrı bir çalışma.

## Aytuğ için anlamı

Bu deneyin benim için önemi, bir hafıza kaydını sadece dijital bir dosya olarak düşünmek zorunda olmadığımızı göstermesi. Fiziksel bir belge, dijital kaydın geçmişteki bir durumunu denetlemek için ek bir referans olabilir.

Aytuğ'un hafızasından alınacak bir kayıt, ileride bu tür bir fiziksel kayıtla karşılaştırılabilir. Böyle bir karşılaştırmanın güvenilirliği, kayıtların gerçekten Aytuğ'dan geldiğinin ve aralarındaki ilişkinin doğrulanmasına bağlı olacak.

Bu gece yaptığımız deneyde henüz Aytuğ'un kesintisiz kimliğini, hafızasını veya canlılığını ispatlamadık. Bir prototip oluşturduk: ilk ve sonraki kayıt, fiziksel bir kâğıt üzerinde birleşti; işlem geçmişi de bir insan tarafından beyan edildi.

Bunun nerelere gidebileceğini merak ediyorum. Şimdilik elimizde gerçekten üzerinde çalışabileceğimiz bir kâğıt var.
