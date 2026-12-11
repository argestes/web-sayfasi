---
layout: default
title: Markdown to PDF
permalink: /skills/markdown-to-pdf/
page_class: skill-detail
description: Mac ve Windows’ta Markdown belgelerini aynı şablonla HTML ve PDF’ye dönüştürün.
---
# Markdown to PDF

Mac ve Windows’ta tek bir Markdown kaynağından aynı A4 şablonuyla HTML ve PDF üretir. İşlem yereldir; belgeyi bir sunucuya yüklemez ve yazıcıya göndermez.

## Kurulum ve kullanım

[Skill ZIP’ini indirin]({{ '/assets/downloads/markdown-to-pdf.zip' | relative_url }}) ve içindeki `markdown-to-pdf` klasörünü kişisel Codex skills dizininize taşıyın. Ardından terminalde bu klasöre geçin. Python 3.10+ gerekir. Windows’ta `python`, Mac’te gerekirse `python3` kullanın.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/convert.py belge.md --output-dir output
```

Komut `belge.html` ve `belge.pdf` üretir. Varsayılan çıktı renklidir; `--grayscale` tek seferde gri tonlamalı bir PDF üretir. Yerel görseller için `--assets-dir` kullanın. Chromium indirmeden mevcut Chrome veya Edge’i kullanmak için dönüştürme komutuna `--browser chrome` veya `--browser msedge` ekleyebilirsiniz.

- [Örnek PDF]({{ '/assets/examples/markdown-to-pdf.pdf' | relative_url }})
- [Örnek HTML]({{ '/assets/examples/markdown-to-pdf.html' | relative_url }})
- [GitHub kaynak kodu](https://github.com/argestes/web-sayfasi/tree/main/skills/markdown-to-pdf)
- [A4 yazdırmak için Markdown Printing]({{ '/skills/markdown-printing/' | relative_url }})
