---
layout: default
title: Markdown to PDF
permalink: /skills/markdown-to-pdf/
page_class: skill-detail
description: Markdown belgelerini ortak Jekyll şablonundan HTML ve PDF olarak üretin. Kurulum, kullanım ve örnek çıktılar.
---
# Markdown to PDF

Markdown belgenizi ortak Jekyll şablonuyla okunabilir HTML ve gerçek PDF çıktısına dönüştürün.

## Neler yapar?

- Türkçe karakterleri ve UTF-8 metinleri korur.
- Başlıkları, listeleri, bağlantıları, tabloları ve kod bloklarını biçimlendirir.
- HTML ve PDF için aynı A4 şablonunu ve CSS'i kullanır.
- Yerel dosyalarla çalışır. Web üzerinden belge yükleme gerektirmez.

## Ön koşullar

Python 3.10 veya üzeri, Ruby 3.1 veya üzeri, Bundler ve Pango gerekir. Jekyll ve WeasyPrint bağımlılıkları skill içindeki `Gemfile` ve `requirements.txt` dosyalarında tanımlıdır.

## Kullanım

Skill klasörünün yolunu `SKILL_DIR` değişkenine atayın. Ardından bağımlılıkları kurun ve belgeyi dönüştürün:

```sh
bash "$SKILL_DIR/scripts/setup.sh"
bash "$SKILL_DIR/scripts/convert.sh" belge.md --output-dir output/pdf
```

Komut aynı klasöre `belge.html` ve `belge.pdf` dosyalarını yazar. Yerel görseller için `--assets-dir` kullanın. Mevcut çıktıları değiştirmek için `--overwrite` seçeneği gerekir.

[WeasyPrint ve Pango kurulum bilgileri](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)

## Örnek ve kaynaklar

- [Örnek PDF]({{ '/assets/examples/markdown-to-pdf.pdf' | relative_url }})
- [Örnek HTML]({{ '/assets/examples/markdown-to-pdf.html' | relative_url }})
- [GitHub skill kaynağı](https://github.com/argestes/web-sayfasi/tree/main/skills/markdown-to-pdf)
- [Skill paketini indir](https://github.com/argestes/web-sayfasi/releases/download/v1.0.2/markdown-to-pdf.zip)
- [Örnek Markdown](https://github.com/argestes/web-sayfasi/blob/main/skills/markdown-to-pdf/examples/example.md)

## Yerel Codex kurulumu

İndirdiğiniz `markdown-to-pdf` klasörünü kişisel Codex `skills` dizininize koyun. Codex'te **Markdown to PDF** adını veya `$markdown-to-pdf` komutunu kullanın. Kurulumun teknik yönergeleri `SKILL.md` içindedir.

[Skills]({{ '/skills/' | relative_url }}) · [Ana sayfa]({{ '/' | relative_url }})
