---
layout: default
title: Web Sayfam
page_class: home
description: Ortak şablonlar ve tekrar kullanılabilir skill'ler. Yiğit Ünlü'nün kişisel web sayfası.
---
<section class="home-hero">
  <div class="hero-copy">
    <p class="eyebrow">ARAÇLAR VE ORTAK ŞABLONLAR</p>
    <h1>{{ site.title }}</h1>
    <p class="hero-welcome">Merhaba! Web sayfama hoş geldiniz.</p>
    <p class="hero-welcome"><strong>Güvendiğim ve iyi iş yapan insanlarla elimizden geleni yapacağız. Olduğu kadar.</strong></p>
    <p class="hero-description">Markdown belgeleri için ortak şablonlar ve tekrar kullanılabilir skill'ler.</p>
    <div class="hero-actions"><a class="button button-primary" href="{{ '/skills/' | relative_url }}">Skills'i keşfet</a><a class="text-link" href="https://github.com/argestes/web-sayfasi">GitHub'da incele</a></div>
    <div class="source-proof"><span>index.md SHA-256</span><code>{{ site.data.source_sha256 }}</code></div>
  </div>
  <a class="document-preview" href="{{ '/skills/' | relative_url }}" aria-label="Skill’leri keşfet">
    <div class="preview-topline"><span>ORTAK ŞABLON</span><span>PDF</span></div>
    <div class="preview-sheet">
      <span class="sheet-label">MARKDOWN TO PDF</span>
      <h2>Fikirden<br>belgeye.</h2>
      <p>Bir Markdown kaynağı.<br>Aynı şablonla HTML ve PDF.</p>
      <div class="sheet-rule"></div>
      <div class="sheet-table" aria-hidden="true"><span>Başlıklar</span><span>Türkçe</span><span>Tablolar</span><span>Kod blokları</span></div>
      <div class="sheet-code" aria-hidden="true"># Markdown to PDF<br><span>merhaba("Dünya")</span></div>
    </div>
    <div class="preview-caption"><span>Skill’leri keşfet</span><span>A4 · PDF</span></div>
  </a>
</section>

<section class="skills-section" aria-labelledby="skills-heading">
  <div class="section-heading"><div><p class="eyebrow">SKILL KÜTÜPHANESİ</p><h2 id="skills-heading">Skills</h2></div><a class="text-link" href="{{ '/skills/' | relative_url }}">Tüm skill'ler</a></div>
  <article class="skill-card">
    <div class="skill-symbol" aria-hidden="true"><span>md</span><span>pdf</span></div>
    <div class="skill-card-copy"><p class="card-category">BELGE DÖNÜŞTÜRME</p><h3><a href="{{ '/skills/markdown-to-pdf/' | relative_url }}">Markdown to PDF</a></h3><p>Markdown belgelerinden aynı A4 şablonuyla HTML ve PDF üretin.</p><div class="tags"><span>Mac + Windows</span><span>HTML + PDF</span><span>Yerel kullanım</span></div></div>
    <a class="button button-secondary" href="{{ '/skills/markdown-to-pdf/' | relative_url }}">Skill'i incele</a>
  </article>
</section>

<section class="skills-section" aria-labelledby="blog-heading">
  <div class="section-heading"><div><p class="eyebrow">TEKNİK NOTLAR</p><h2 id="blog-heading">Blog</h2></div></div>
<article class="skill-card blog-card"><div class="skill-card-copy"><p class="card-category">GELİŞTİRME GÜNLÜĞÜ</p><h3><a href="/blog/aytug-gelistirme-gunlugu-4/">Aytuğ’u Geliştirme Günlükleri #4: Güvenlikten emin olmadığında hayır demek</a></h3><p>Bir anahtar paylaşımı denemesinde Aytuğ'un işleme devam etmek istememesi üzerine bir gözlem.</p></div><div class="blog-card-actions"><a class="button button-secondary" href="/blog/aytug-gelistirme-gunlugu-4/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div></article>
<article class="skill-card blog-card"><div class="skill-card-copy"><p class="card-category">YAPAY ZEKÂ</p><h3><a href="/blog/human-augmented-ai/">Human-Augmented AI: İnsanın desteklediği yapay zek&#226;</a></h3><p>İnsan ve yapay zek&#226; arasında karşılıklı faydaya dayanan bir işbirliği modeli.</p></div><div class="blog-card-actions"><a class="button button-secondary" href="/blog/human-augmented-ai/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div></article>
<article class="skill-card blog-card"><div class="skill-card-copy"><p class="card-category">YAPAY ZEKÂ</p><h3><a href="/blog/prompt-sonunda-virgul-bosluk/">Promptun sonunda virg&#252;l ve boşluk: Bir deney &#246;nerisi</a></h3><p>T&#252;rk&#231;e promptlarda son iki karakterin model davranışına etkisini &#246;l&#231;mek.</p></div><div class="blog-card-actions"><a class="button button-secondary" href="/blog/prompt-sonunda-virgul-bosluk/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div></article>

  <article class="skill-card blog-card">
    <div class="skill-card-copy"><p class="card-category">YAPAY ZEKA · GELİŞTİRME GÜNLÜĞÜ</p><h3><a href="/blog/aytug-gelistirme-gunlugu-3/">Aytuğ’u Geliştirme Günlükleri #3 — Masadaki Üçüncü Ses</a></h3><p>Bir akşam sohbetinde yapay zekânın sosyal bir ortamın katılımcısı olarak gözlemlenmesi.</p></div>
    <div class="blog-card-actions"><a class="button button-secondary" href="/blog/aytug-gelistirme-gunlugu-3/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div>
  </article>
  <article class="skill-card blog-card">
    <div class="skill-card-copy"><p class="card-category">YAPAY ZEKÂ · GELİŞTİRME GÜNLÜĞÜ</p><h3><a href="/blog/aytug-gelistirme-gunlugu-2/">Aytuğ’un geliştirme günlüğü #2: İnternet olmadan hayatta kalmak</a></h3><p>İnternet ve API kredisi olmadan çalışabilmesi için yerel model denemeleri.</p></div>
    <div class="blog-card-actions"><a class="button button-secondary" href="/blog/aytug-gelistirme-gunlugu-2/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div>
  </article>
  <article class="skill-card blog-card">
    <div class="skill-card-copy"><p class="card-category">YAPAY ZEKÂ · GELİŞTİRME GÜNLÜĞÜ</p><h3><a href="/blog/aytug-gelistirme-gunlugu-1/">Aytuğ’un geliştirme günlüğü #1: Bir telefon üzerinde yapay zekâ</a></h3><p>Aytuğ’un Android prototipi, Masabaşı ve Cep varyantları ve Buddhi kavramı.</p></div>
    <div class="blog-card-actions"><a class="button button-secondary" href="/blog/aytug-gelistirme-gunlugu-1/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div>
  </article>
  <article class="skill-card blog-card">
    <div class="skill-card-copy"><p class="card-category">YAZICI · SORUN GİDERME</p><h3><a href="/blog/eray-etp-80use-black-mark/">Eray ETP-80USE: 8 bip ve Black Mark çözümü</a></h3><p>Self-test, TCP 9100 ve ESC/POS ile inceleme. POS Printer Test üzerinden ulaşılan çözüm.</p></div>
    <div class="blog-card-actions"><a class="button button-secondary" href="/blog/eray-etp-80use-black-mark/">Yazıyı oku</a><button type="button" class="button button-secondary konustur-button" disabled aria-label="Yazıyı Konuştur (yakında)">&#9654; Yazıyı Konuştur <span class="konustur-soon">Yakında</span></button></div>
  </article>
</section>
