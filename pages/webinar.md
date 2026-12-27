---
layout: default
title: Webinar
permalink: /webinar/
page_class: webinar-page
description: Yiğit Ünlü'nün webinarlarına kayıt ol.
---
<section class="webinar-panel" aria-labelledby="webinar-title">
  <div>
    <p class="eyebrow">WEBINAR</p>
    <h1 id="webinar-title">Kaydol</h1>
    <p>Bir sonraki webinar için e-posta adresini bırak. Etkinlik bilgileri belirlendiğinde bu adres üzerinden iletişim kurulabilir.</p>
  </div>
  <form id="webinar-registration" action="/api/webinar/register" method="post" class="webinar-form">
    <label for="webinar-email">E-posta adresi</label>
    <input id="webinar-email" name="email" type="email" autocomplete="email" maxlength="254" required placeholder="ornek@eposta.com">
    <div class="webinar-trap" aria-hidden="true"><label for="webinar-website">Web sitesi</label><input id="webinar-website" name="website" type="text" autocomplete="off" tabindex="-1"></div>
    <button type="submit" class="button button-primary">Kaydol</button>
    <p class="webinar-privacy">E-posta adresin yalnızca webinar kaydı ve ilgili bilgilendirme amacıyla saklanır.</p>
    <p id="webinar-result" role="status" aria-live="polite"></p>
    <noscript>Kayıt için JavaScript'i etkinleştir.</noscript>
  </form>
</section>
<script src="{{ '/assets/js/webinar.js' | relative_url }}" defer></script>
