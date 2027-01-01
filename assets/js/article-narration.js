(() => {
  'use strict';
  const root = document.querySelector('[data-article-narration]');
  if (!root) return;
  const service = 'https://konustur.yigitunlu.tr';
  const slug = root.dataset.articleNarration;
  const toggle = root.querySelector('button');
  const audio = root.querySelector('audio');
  const live = root.querySelector('[role="status"]');
  const progress = root.querySelector('progress');
  const progressText = root.querySelector('.narration-progress-text');
  if (!/^[a-z0-9-]+$/.test(slug) || !toggle || !audio || !live || !progress) return;

  const blobs = new Map();
  let manifest = null, cursor = 0, loaded = -1, wanted = false, busy = false, complete = false;
  let failed = false;
  const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
  function say(message) { live.textContent = message; }
  function label(message) { toggle.textContent = message; }
  function renderProgress() {
    if (!manifest) { progress.hidden = true; progressText.hidden = true; return; }
    const total = manifest.parts.length;
    const fraction = loaded === cursor && Number.isFinite(audio.duration) && audio.duration > 0
      ? Math.min(1, audio.currentTime / audio.duration) : 0;
    progress.hidden = false; progressText.hidden = false;
    progress.max = total; progress.value = complete ? total : Math.min(total, cursor + fraction);
    progressText.textContent = complete ? total + ' / ' + total + ' bölüm tamamlandı'
      : 'Bölüm ' + Math.min(cursor + 1, total) + ' / ' + total;
  }
  function refreshButton() {
    label(wanted ? 'Ⅱ Duraklat' : complete ? '▶ Yeniden dinle' : failed ? '▶ Tekrar dene' :
      manifest ? '▶ Devam et' : '▶ Yazıyı Konuştur');
    toggle.setAttribute('aria-label', wanted ? 'Seslendirmeyi duraklat' : complete ? 'Yazıyı yeniden dinle'
      : failed ? 'Seslendirmeyi tekrar dene' : manifest ? 'Seslendirmeye devam et' : 'Yazıyı Konuştur');
  }
  async function readError(response) {
    if (response.status === 429) return new Error('Günlük seslendirme sınırı doldu. Daha sonra tekrar deneyebilirsiniz.');
    if (response.status === 404) return new Error('Bu yazının seslendirmesi henüz bulunamadı.');
    if (response.status === 503) return new Error('Seslendirme servisi geçici olarak kullanılamıyor.');
    return new Error('Seslendirme tamamlanamadı. Lütfen tekrar deneyin.');
  }
  async function getManifest() {
    const response = await fetch(service + '/api/articles/' + encodeURIComponent(slug),
      { credentials: 'omit', cache: 'no-store', headers: { Accept: 'application/json' } });
    if (!response.ok) throw await readError(response);
    const data = await response.json();
    if (data.slug !== slug || !/^[a-f0-9]{16,128}$/.test(data.version) ||
        !Array.isArray(data.parts) || data.parts.length < 1 || data.parts.length > 100) {
      throw new Error('Yazının seslendirme bilgisi doğrulanamadı.');
    }
    const parts = data.parts.map((part, index) => {
      if (part.index !== index || typeof part.url !== 'string') throw new Error('Ses bölümü doğrulanamadı.');
      const url = new URL(part.url, service);
      const wantedPath = '/api/articles/' + slug + '/' + data.version + '/' + index;
      if (url.origin !== service || url.pathname !== wantedPath || url.search || url.hash ||
          url.username || url.password) throw new Error('Ses adresi doğrulanamadı.');
      return { index, url: url.href };
    });
    return { version: data.version, parts };
  }
  async function acceptAudio(response, index) {
    const blob = await response.blob();
    if (!/^audio\/(?:wav|x-wav|wave)(?:;|$)/i.test(blob.type) || blob.size < 44) {
      throw new Error('Geçerli bir ses alınamadı. Lütfen tekrar deneyin.');
    }
    const url = URL.createObjectURL(blob);
    blobs.set(index, url);
    return url;
  }
  function waitFrom(response) {
    const raw = response.headers.get('Retry-After');
    if (raw) {
      const n = Number(raw);
      if (Number.isFinite(n) && n > 0) return Math.min(15000, Math.max(1000, n * 1000));
      const date = Date.parse(raw);
      if (Number.isFinite(date)) return Math.min(15000, Math.max(1000, date - Date.now()));
    }
    return 1500;
  }
  async function getPart(part) {
    if (blobs.has(part.index)) return blobs.get(part.index);
    // A cached GET costs nothing. A missing part is generated only while the reader has requested playback.
    for (let attempt = 0; attempt < 40; attempt++) {
      if (!wanted) return null;
      let response = await fetch(part.url, { credentials: 'omit', cache: 'default' });
      if (response.ok && response.status === 200) return acceptAudio(response, part.index);
      if (response.status !== 404 && response.status !== 202) throw await readError(response);
      if (!wanted) return null;
      if (response.status === 404) {
        response = await fetch(part.url, { method: 'POST', credentials: 'omit', cache: 'no-store' });
        if (response.ok && response.status === 200) return acceptAudio(response, part.index);
        if (response.status !== 202) throw await readError(response);
      }
      if (!wanted) return null;
      say('Ses bölümü hazırlanıyor…');
      await delay(waitFrom(response));
    }
    throw new Error('Ses hazırlanması beklenenden uzun sürdü. Tekrar deneyebilirsiniz.');
  }
  function done() {
    wanted = false; complete = true; failed = false; busy = false;
    say('Seslendirme tamamlandı. Aynı sesi yeniden dinleyebilirsiniz.');
    renderProgress(); refreshButton();
  }
  async function startOrContinue() {
    if (busy || !wanted) return;
    busy = true; failed = false;
    try {
      if (!manifest) {
        say('Yazının seslendirme bilgisi alınıyor…');
        manifest = await getManifest();
        renderProgress(); refreshButton();
      }
      if (!wanted) return;
      if (cursor >= manifest.parts.length) { done(); return; }
      if (loaded !== cursor) {
        say('Bölüm ' + (cursor + 1) + ' / ' + manifest.parts.length + ' yükleniyor…');
        const url = await getPart(manifest.parts[cursor]);
        if (!wanted || !url) return;
        audio.pause(); audio.src = url; audio.load(); loaded = cursor;
      }
      if (!wanted) return;
      try {
        await audio.play();
      } catch (error) {
        // Some browsers require a second direct tap after asynchronous loading.
        wanted = false;
        if (error && error.name === 'NotAllowedError') say('Ses hazır. Başlatmak için tekrar oynat düğmesine dokunun.');
        else { failed = true; say('Ses oynatılamadı. Tekrar deneyebilirsiniz.'); }
        return;
      }
      if (!wanted) { audio.pause(); return; }
      say('Ses oynatılıyor.');
    } catch (error) {
      failed = true; wanted = false;
      say(error instanceof TypeError ? 'Seslendirme bağlantısı kesildi. Tekrar deneyebilirsiniz.'
        : error.message || 'Seslendirme tamamlanamadı. Tekrar deneyebilirsiniz.');
    } finally {
      busy = false; refreshButton(); renderProgress();
    }
  }
  toggle.addEventListener('click', () => {
    if (wanted) {
      wanted = false; audio.pause();
      say(busy ? 'Duraklatıldı. Devam ettiğinizde kalan bölüm hazırlanacak.' : 'Ses duraklatıldı.');
      refreshButton(); return;
    }
    if (complete) { cursor = 0; complete = false; loaded = -1; }
    wanted = true; failed = false; refreshButton(); renderProgress();
    void startOrContinue();
  });
  audio.addEventListener('timeupdate', renderProgress);
  audio.addEventListener('loadedmetadata', renderProgress);
  audio.addEventListener('ended', () => {
    if (loaded !== cursor || !manifest) return;
    cursor++;
    if (cursor >= manifest.parts.length) { done(); return; }
    renderProgress();
    if (wanted) void startOrContinue();
    else { say('Ses duraklatıldı.'); refreshButton(); }
  });
  audio.addEventListener('error', () => {
    if (loaded < 0 || !wanted) return;
    wanted = false; failed = true; loaded = -1;
    say('Ses oynatılamadı. Tekrar deneyebilirsiniz.'); refreshButton();
  });
  window.addEventListener('pagehide', event => {
    wanted = false; audio.pause(); refreshButton();
    if (!event.persisted) { for (const url of blobs.values()) URL.revokeObjectURL(url); blobs.clear(); }
  });
  refreshButton(); renderProgress();
})();
