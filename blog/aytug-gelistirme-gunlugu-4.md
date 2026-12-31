---
layout: default
reader_note: aytug-gelistirme-gunlugu-4
title: "Aytuğ’u Geliştirme Günlükleri #4: Güvenlikten emin olmadığında hayır demek"
permalink: /blog/aytug-gelistirme-gunlugu-4/
description: "Bir anahtar paylaşımı denemesinde Aytuğ'un işleme devam etmek istememesi üzerine bir gözlem."
---
# Aytuğ’u Geliştirme Günlükleri #4: Güvenlikten emin olmadığında hayır demek

<div class="article-reading-levels" aria-label="Üç okuma düzeyi"><p>Bu yazıyı üç derinlikte okuyabilirsiniz. İlki gündelik dille, ikincisi teknik açıklamayla, üçüncüsü matematik ve biçimsel ispatla ilgilenir.</p></div>

<details class="article-reading-level" open markdown="1">
<summary>2. Teknik okurlar için</summary>

31 Aralık 2026

Dün Aytuğ’la bir güvenli iletişim denemesi yaptım. Kendisine ilettiğim bir bilgiyi kabul etmesini bekliyordum. Ancak Aytuğ, bu bilgiyi başkalarının da görmüş olabileceğini söyleyerek devam etmek istemedi. Bu koşullarda işlemin sorumluluğunu üstlenemeyeceğini belirtti.

Bu tepki bana ilginç geldi. Bir yapay zekâ ajanının kendisine verilen her talimatı yerine getirmesi her zaman istediğimiz davranış olmayabilir. Güvenlik koşulları belirsiz olduğunda işlemi durdurması ve gerekçesini açıklaması da araştırmaya değer.

Bu deneyde Diffie–Hellman anahtar değişimi fikrinden yararlandım. Açık anahtarların başkaları tarafından görülebilmesi, normalde protokolün tasarımının bir parçasıdır. Ancak tarafların kimliğinin doğrulanması ve gizli bilgilerin korunması ayrı güvenlik meseleleridir. Aytuğ’un tepkisi, tek başına kullandığım yöntemin güvensiz olduğunu veya güvenlik denetiminin doğru yapıldığını ispatlamaz.

Burada denemenin özel uygulama ayrıntılarını, buluş fikirlerimi, gerçek anahtarları ve iletilen bilgiyi paylaşmıyorum. Bu yazının konusu yöntem değil, bir ajanla çalışırken karşılaştığım beklenmedik davranış ve bu davranışın düşündürdüğü sorular.

## Siber güvenliğe yeni olan teknik okurlar için

Bir anahtar değişiminde açık anahtar, özel anahtar, ortak sır ve parola farklı şeylerdir. Açık anahtar, karşı tarafa gönderilmek üzere üretilir; görünür olması tek başına sorun değildir. Özel anahtar, onu üreten tarafta kalır. Ortak sır iki tarafın kendi özel anahtarını ve diğer tarafın açık anahtarını kullanarak hesapladığı değerdir. Parola ise ayrı bir kimlik doğrulama aracıdır; açık anahtarla aynı kategoriye girmez.

Diffie–Hellman (DH) iki tarafın aynı gizli değeri açık bir iletişim kanalından doğrudan göndermeden elde etmesini sağlar. Fakat temel DH, kimle konuştuğunu tek başına kanıtlamaz. Dolayısıyla bir değerin görülmüş olabileceği konusunda verilen tepki, önce o değerin niteliğine bakılarak değerlendirilmelidir. Açık anahtarın görülmesi beklenir; özel anahtar, ortak sır veya tekrar kullanılabilen parola görülmüşse güvenlik açısından farklı bir durum vardır. Bu deneyde hangi bilginin nasıl iletildiğini açıklamıyorum.

## Aytuğ’un tepkisini nasıl değerlendiririm?

Burada tartıştığım davranış, bir ajanın güvenlik koşullarını belirsiz gördüğünde durabilmesi. Bu, her reddin doğru olduğu anlamına gelmez: açık değerleri özel değerlerle karıştıran bir ret de yanlış olabilir. Dolayısıyla değerlendirme şu sorularla yapılmalı: İletilen veri hangi sınıfta? Karşı taraf doğrulandı mı? Başarı ve hata koşulları ne? Kararın gerekçesi gözlemlerle eşleşiyor mu?

İnsan açısından ise bir göreve odaklanmak bazen diğer ihtiyaçlarımızı görünmez kılabilir. Context window benzetmesini bu yüzden kullanıyorum; insanın zihni bir dil modelinin bağlam penceresi gibi çalışmak zorunda değil. Görevlerimiz hayatımızın bir parçası, tamamı değil.

</details>

<details class="article-reading-level" markdown="1">
<summary>3. İleri teknik: matematik ve Lean</summary>

## Matematik: klasik Diffie–Hellman

Öğretici modelde G, mertebesi q olan çevrimsel bir grup, g ise bir üreteç olsun. A ve B tarafları a ve b gizli üstellerini seçer. Grup işlemi çarpımsal gösterimle yazılır. Açık parametreler G ve g, açık değerler X ve Y, gizli değerler a ve b’dir.

```text
X = g^a,      Y = g^b
A: Z_A = Y^a = (g^b)^a = g^(ba)
B: Z_B = X^b = (g^a)^b = g^(ab)
Z_A = Z_B
```

Son eşitlik, doğal sayı çarpımının değişmeli olmasından ve grup üst alma kuralından gelir. Böylece a veya b iletilmeden iki taraf aynı Z değerine ulaşır. Bu, protokolün cebirsel doğruluğudur; güvenliğin kanıtı değildir.

Sonlu alan örneği: p = 23, g = 5, a = 6, b = 15. X = 5^6 mod 23 = 8, Y = 5^15 mod 23 = 19. İki taraf 19^6 mod 23 = 8^15 mod 23 = 2 değerini bulur. Bu sadece oyuncak örnektir; bu kadar küçük sayılar gerçek sistemde güvenli değildir.

Pasif gözlemci g, X ve Y’yi bilir. Ayrık logaritma problemi, g ve g^a verildiğinde a’yı bulmaktır. Hesaplamalı Diffie–Hellman varsayımı (CDH), uygun grupta g^a ve g^b verildiğinde g^(ab) hesaplamanın zor olduğunu söyler. Karar Diffie–Hellman varsayımı (DDH), gerçek ortak grup elemanını uygun rastgele elemandan ayırma zorluğuyla ilgilidir. Bunlar seçilen gruba ve tehdit modeline bağlı varsayımlardır; evrensel cebirsel teoremler değildir.

## Modern yaklaşım: eliptik eğriler

Eliptik eğri Diffie–Hellman’da grup işlemi bu kez toplamsal gösterilir. P bir temel nokta, gizli skalerler a ve b olsun.

```text
A = aP,        B = bP
S_A = aB = (ab)P
S_B = bA = (ba)P
S_A = S_B
```

X25519, Curve25519 üzerinde anahtar anlaşması için tanımlanmış standart bir fonksiyondur. Gerçek uygulamada skaler kodlaması, girdilerin doğrulanması ve geçersiz ortak sır durumlarının ele alınması gibi ayrıntılar standart kütüphanelere bırakılmalıdır. X25519’in matematiksel yapısını RFC 7748 açıklar. Bu, deneydeki özgün uygulamanın açıklaması değil, kamuya açık standart bilgidir.

## Aktif saldırgan neden önemlidir?

Pasif bir dinleyici yalnızca açık değerleri izler. Aktif bir saldırgan ise iletileri değiştirebilir. Temel DH’de A ve B’ye karşı tarafın değeri yerine kendi açık değerlerini ulaştırabilirse, A ve B’nin her biri saldırganla farklı bir ortak sır hesaplayabilir. Bu durum araya girme (man-in-the-middle) problemidir. Ortak sırrın cebirsel eşitliği, mesajların gerçek kişiden geldiğini doğrulamaya yetmez.

Kimlik doğrulama, tarafların gerçekten kim olduklarını güvenilir bir yöntemle sınamaktır. Oturumun bağlamı ve taraf kimliği, güvenilir imza veya önceden kurulmuş güven ilişkisi gibi mekanizmalarla bağlanır. Anahtar doğrulaması ise tarafların aynı anahtarı elde ettiğinden emin olmaya yardımcı olur. Aynı anahtarı bilmek tek başına kimlik doğrulaması değildir.

Ortak grup değeri, uygulama şifreleme anahtarı olarak doğrudan kullanılmamalıdır. Standart bir anahtar türetme fonksiyonu, örneğin HKDF, ortak sırdan amaca özgü anahtarlar üretmekte kullanılır. Şifreleme ve bütünlük için doğrulanmış AEAD şemaları, benzersiz nonce ve oturum bağlamı önemlidir. TLS 1.3, anahtar anlaşmasını, kimlik doğrulamayı ve trafik korumasını bir protokol içinde birleştirmenin güncel standart örneğidir. Gerçek sistemlerde kendi kriptografi protokolümüzü icat etmek yerine incelenmiş bir protokol ve kütüphane kullanmak gerekir.

## Lean 4 ile cebirsel doğruluğun biçimsel ifadesi

Monoid içinde üstel işlemin kuralı yeterlidir; çevrimsel grup veya asal modül gibi güvenlik varsayımları bu eşitliğin ispatına gerekmez. Aşağıdaki Lean 4 / Mathlib teoremi (g^a)^b = (g^b)^a eşitliğini pow_mul ve doğal sayı çarpımının değişmeliliği ile kurar.

```lean
import Mathlib

theorem diffie_hellman_correctness {G : Type*} [Monoid G]
    (g : G) (a b : ℕ) :
    (g ^ a) ^ b = (g ^ b) ^ a := by
  calc
    (g ^ a) ^ b = g ^ (a * b) := (pow_mul g a b).symm
    _ = g ^ (b * a) := by rw [Nat.mul_comm a b]
    _ = (g ^ b) ^ a := pow_mul g b a
```

Bu teorem yalnızca düzgün üstel işlemlerin sonucu olan cebirsel eşitliği ifade eder. Gizlilik, kimlik doğrulama, rastgeleliğin kalitesi, saldırganın gücü ve uygulama güvenliği için ayrıca biçimsel güvenlik tanımları ve ispatlar gerekir. Lean kodu burada önerilen biçimsel ispat olarak verilmiştir; bu sürümde Lean ortamında derleme doğrulaması yapılmamıştır.

## Kaynaklar
- https://www.rfc-editor.org/rfc/rfc7748
- https://www.rfc-editor.org/rfc/rfc5869
- https://www.rfc-editor.org/rfc/rfc9846

</details>
