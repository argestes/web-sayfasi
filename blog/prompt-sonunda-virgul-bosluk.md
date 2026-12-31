---
layout: default
reader_note: prompt-sonunda-virgul-bosluk
title: "Promptun sonunda virgül ve boşluk: Bir deney önerisi"
permalink: /blog/prompt-sonunda-virgul-bosluk/
description: "Türkçe promptlarda son iki karakterin model davranışına etkisini ölçmek."
---
# Promptun sonunda virgül ve boşluk: Bir deney önerisi

<p><em>31 Aralık 2026 · araştırma notu</em></p>
<p>Bir promptun sonunda yer alan küçücük bir ayrıntı, modelin yanıtını değiştirebilir mi? Araştırmak istediğim yöntem, mesajın sonuna virgül ve ardından tek bir boşluk eklemek. Henüz bu tekniğin daha iyi sonuç verdiğini göstermiş bir deneyimiz yok.</p>
<h2>Neden araştırmaya değer?</h2>
<p>Dil modelleri metni token adı verilen parçalara ayırarak işler. Noktalama ve boşluklar bu temsili etkileyebilir. <a href="https://platform.openai.com/tokenizer">OpenAI tokenizer açıklaması</a>. Ayrıca Sclar ve arkadaşlarının çalışması bazı modellerin anlamı koruyan biçim değişikliklerine bile duyarlı olabildiğini gösteriyor. Bu bulgu virgül-boşluk hipotezini kanıtlamıyor, ancak küçük biçim farklılıklarını sınamayı anlamlı kılıyor. <a href="https://arxiv.org/abs/2310.11324">Sclar ve diğerleri, 2023</a>.</p>
<h2>Türkçe deney tasarımı</h2>
<p>Aynı Türkçe istemleri dört sonlandırma koşulunda karşılaştıracağız. Aşağıdaki JSON dizelerindeki tırnaklar yalnızca son boşluğu görünür kılmak için örnektir; gönderilen istemin parçası değildir.</p>
<pre><code>"Fotosentezi iki cümleyle açıkla"
"Fotosentezi iki cümleyle açıkla,"
"Fotosentezi iki cümleyle açıkla "
"Fotosentezi iki cümleyle açıkla, "</code></pre>
<ul><li>Farklı çeşitlerde Türkçe sorular: bilgi, açıklama, özetleme ve yaratıcı devam.</li><li>Her koşulda aynı model sürümü, sistem talimatı, bağlam ve örnekleme ayarları.</li><li>Sıra rastgeleleştirilir, her örnek birden çok kez çalıştırılır; gerçek gönderilen metin ve son karakterler kaydedilir. Arayüzün sondaki boşluğu silmediği doğrulanır.</li><li>Yanıt kalitesi, talimata uyum, devam etme eğilimi ve uzunluğu önceden belirlenen Türkçe değerlendirme ölçütleriyle karşılaştırılır.</li></ul>
<h2>Sonuç</h2>
<p>Virgül ve boşluğun etkisini varsayıyoruz, henüz ölçmedik. Sonuç değişmiyorsa bunu da raporlayacağız. Chat tabanlı sistemlerde kullanıcı mesajının sonu ayrıca rol ve mesaj sınırlarıyla temsil edilebilir; bu nedenle bir tamamlamanın davranışını her modele genelleyemeyiz.</p>
<p>Bu yazının amacı bir “prompt hilesi” önermekten önce, küçük ve ölçülebilir bir araştırma sorusunu açıkça tanımlamaktır.</p>
