# Webinar kayıt API'si

Node 22+ ve yerel SQLite, harici servise veya AI API'sine ihtiyaç duymaz.
Kayıt: POST /api/webinar/register, JSON { "email": "...", "website": "" }.
Aynı adresle tekrar kayıt güvenli ve tekrarsızdır. Sadece onaylı site origin'i kabul edilir. Kayıtları dışarı açan HTTP uç noktası yoktur. E-posta ve UTC kayıt zamanı dışında kalıcı veri toplanmaz.

## Dağıtım
Bu dizinde Docker imajını oluşturun. Kalıcı /data volume bağlayın; servisi mevcut Nginx ile aynı özel Docker ağına ekleyin, portu internete yayınlamayın. Servis adı webinar-api olsun. `deploy/webinar-nginx.conf` içeriğini mevcut sunucu bloğuna ekleyin; önce nginx -t ile doğrulayın. API çalıştıktan sonra statik Jekyll release'i yayınlayın.
Veriler özel volume'da kalır. Yalnız sunucunun yetkili yöneticisi SQLite dosyasından kayıt listesini alabilir. Kayıt talebi dışında e-posta gönderen otomasyon yoktur. Spam koruması: origin kontrolü, honeypot, boyut sınırı, kısıtlı istek oranı. Üretimde yüksek trafik beklenirse reverse proxy seviyesinde rate limit ve bot koruması ekleyin.

Yerel test: node --test webinar-api/server.test.mjs (repo kökünden).
