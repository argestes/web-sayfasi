# Yiğit Ünlü Web Sayfası

Jekyll ile oluşturulan kişisel web sitesi.

Yerel sunucuyu başlatın:

```sh
bundle install
bundle exec jekyll serve
```

Tarayıcıda `http://127.0.0.1:4000/` adresini açın.

Statik siteyi derleyin:

```sh
bundle exec jekyll build
```

Derlenen dosyalar `_site/` klasörüne yazılır.

## Sürüm yayımlama

1. Kaynak değişikliklerini `main` dalına gönderin.
2. İlgili commit için `v1.1.0` gibi yeni bir tag oluşturun.
3. GitHub'da bu tag ile normal bir release yayımlayın.

`Build release site` iş akışı tag'in kaynaklarını derler. Release'e `site.tar.gz` ve `site.tar.gz.sha256` dosyalarını ekler. Mevcut dosyaları karşılaştırır ve üzerine yazmaz. Eksik dosyaları ekler. Eski bir release için Actions panelinden aynı iş akışını tag girdisiyle çalıştırabilirsiniz.

TrueNAS Apps içindeki ayrı deploy uygulaması, son normal release'i 60 saniyede bir kontrol eder. Paket hazır olduğunda indirir ve kaynak commit'ini doğrular. NAS üzerinde Jekyll derlemesi yapılmaz. GitHub token'ı, gelen webhook veya NAS yönetim erişimi gerekmez.

## Dağıtım ve izleme

Nginx, veri dizinindeki `current` bağlantısını salt okunur kullanır. Deploy uygulaması yeni paketi ayrı sürüm dizinine açar. Ardından `current` bağlantısını atomik değiştirir. HTTP kontrolü sürüm bilgisini ve ana sayfa hash'ini karşılaştırır. Kontrol başarısızsa önceki sürüme döner. Kesilen bir dağıtım, uygulama yeniden başladığında önceki sürüme döner.

TrueNAS Apps panelinde deploy uygulamasının loglarını ve sağlık durumunu izleyin. Uygulamanın Shell ekranında durumu okuyun:

```sh
python /app/deployer.py --status
```

Kalıcı veri dizininde `state.json`, `heartbeat.json` ve `events.jsonl` bulunur. Sürümler `releases/` altında tutulur. Uygulama ayarları ve sunucuya özel yollar bu depoda tutulmaz.

## Geri alma

Deploy uygulamasının Shell ekranında önceki sürüme dönün:

```sh
python /app/deployer.py --rollback previous
```

Bu komut otomatik dağıtımı duraklatır. Tekrar etkinleştirin:

```sh
python /app/deployer.py --resume
```

Sonraki kontrolde GitHub'daki son release tekrar seçilir. Aynı release yeniden dağıtılmaz. Başarısız paket 15 dakika sonra tekrar denenir. `--resume` hata bekleme süresini de sıfırlar.

## Sınırlar

Yalnız `argestes/web-sayfasi` deposu, yayımlanmış normal release'ler ve `vMAJOR.MINOR.PATCH` tag'leri kabul edilir. Tag ve asset dosyalarını yayımdan sonra değiştirmeyin. Yeni içerik için yeni release oluşturun.

Checksum, aktarım bütünlüğünü kontrol eder. Aynı release üzerinden geldiği için bağımsız bir imza değildir. Repo ve GitHub hesabının güvenliği önemlidir.

Arşivlerde bağlantılar, özel dosyalar, gizli yollar ve üst dizine çıkan yollar reddedilir. Sınırlar: sıkıştırılmış paket 64 MiB, açılmış içerik 256 MiB, 10.000 dosya ve dizin. Ana sayfa sağlık kontrolü en fazla 8 MiB okur. Eski sürümler otomatik silinmez; disk alanını izleyin.

HTTP kontrolü ilk geçişi kapsar. Daha sonraki uygulama sorunları için sürekli otomatik geri alma yapılmaz. Apps sağlık kontrolü ayrıca çalışma durumunu gösterir.

## Test

```sh
python3 -m unittest discover -s tests -v
```
