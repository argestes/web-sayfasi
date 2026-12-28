---
layout: default
title: Newsletter
permalink: /newsletter/
page_class: newsletter-page
description: Yeni haberler ve duyurular için haber kanallarına katıl.
---
<section class="newsletter-panel" aria-labelledby="newsletter-title">
  <p class="eyebrow">NEWSLETTER</p>
  <h1 id="newsletter-title">Haberlerden haberdar ol.</h1>
  <p>Yeni yazılar, projeler, webinarlar ve duyurular. Dilediğin kanaldan katıl.</p>
  <div class="newsletter-channels">
    <article class="newsletter-channel">
      <p class="eyebrow">E-POSTA</p>
      <h2>Google Groups</h2>
      <p>Duyuruları e-posta ile takip et ve arşive eriş.</p>
      {% if site.newsletter.google_group_url and site.newsletter.google_group_url != '' %}
      <a class="button button-primary" href="{{ site.newsletter.google_group_url | escape }}">Google grubuna katıl</a>
      {% else %}
      <button class="button button-secondary" disabled>Yakında</button>
      {% endif %}
    </article>
    <article class="newsletter-channel">
      <p class="eyebrow">TELEFON</p>
      <h2>WhatsApp</h2>
      <p>Yeni haberleri WhatsApp üzerinden takip et.</p>
      {% if site.newsletter.whatsapp_group_url and site.newsletter.whatsapp_group_url != '' %}
      <a class="button button-primary" href="{{ site.newsletter.whatsapp_group_url | escape }}">WhatsApp grubuna katıl</a>
      {% else %}
      <button class="button button-secondary" disabled>Yakında</button>
      {% endif %}
      <p class="newsletter-privacy">WhatsApp gruplarında telefon numaran diğer üyelerce görülebilir.</p>
    </article>
  </div>
</section>
