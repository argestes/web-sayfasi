(() => {
  "use strict";
  const form = document.getElementById("webinar-registration");
  const result = document.getElementById("webinar-result");
  const button = form.querySelector("button[type=submit]");
  form.addEventListener("submit", async event => {
    event.preventDefault();
    if (button.disabled || !form.reportValidity()) return;
    button.disabled = true;
    result.textContent = "Kaydediliyor…";
    result.dataset.state = "pending";
    try {
      const data = new FormData(form);
      const response = await fetch(form.action, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({email: data.get("email"), website: data.get("website")}),
        credentials: "same-origin",
        signal: AbortSignal.timeout(10000),
      });
      const body = await response.json().catch(() => ({}));
      if (!response.ok || body.accepted !== true) {
        throw new Error(response.status === 429 ? "Biraz bekleyip tekrar dene." : "Kayıt alınamadı. Tekrar deneyebilirsin.");
      }
      result.textContent = "Kaydın alındı. Teşekkürler!";
      result.dataset.state = "success";
      form.reset();
    } catch (error) {
      result.textContent = error.name === "TimeoutError" ? "Bağlantı zaman aşımına uğradı. Tekrar dene." : error.message;
      result.dataset.state = "error";
    } finally { button.disabled = false; }
  });
})();
