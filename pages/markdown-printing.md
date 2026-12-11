---
layout: default
title: Markdown Printing
permalink: /skills/markdown-printing/
page_class: skill-detail
description: Mac veya Windows’ta Markdown belgesini tek bir siyah-beyaz A4 PDF olarak hazırlayıp seçilen yazıcıya gönderin.
---
# Markdown Printing

Önce tek bir siyah-beyaz A4 PDF hazırlar. Çıktıyı kontrol ettikten sonra aynı PDF’yi seçtiğiniz yazıcıya gönderebilirsiniz. Yazıcı adı pakete gömülü değildir; varsayılan yazıcıya kendiliğinden gönderim yapılmaz.

## Kurulum

[Skill ZIP’ini indirin]({{ '/assets/downloads/markdown-printing.zip' | relative_url }}) ve `markdown-printing` klasörünü [Markdown to PDF]({{ '/skills/markdown-to-pdf/' | relative_url }}) klasörünün yanına koyun. İki komut da aynı Python ortamını kullanır.

- **Mac:** Sisteme eklenmiş bir yazıcının CUPS kuyruk adını `lpstat -p` ile bulun.
- **Windows:** Yazıcıyı Windows’a ekleyin ve [SumatraPDF](https://www.sumatrapdfreader.org/) kurun. PowerShell’de `Get-Printer | Select-Object Name` ile tam kuyruk adını bulun. SumatraPDF standart konumda değilse `--sumatra` ile çalıştırılabilir dosyasını belirtin.

## Kullanım

`markdown-printing` klasöründen çalıştırın (`python3` gerekebilir):

```sh
python scripts/print_markdown.py prepare belge.md --output-dir output
python scripts/print_markdown.py send output/belge-grayscale.pdf --printer "Yazıcı adı" --dry-run
```

PDF’yi gözden geçirin. Gerçekten yazdırmak istediğinizde ikinci komutu `--dry-run` olmadan çalıştırın. Yazdırma komutunun başarılı olması, kâğıdın fiziksel olarak çıktığını doğrulamaz.

[GitHub kaynak kodu](https://github.com/argestes/web-sayfasi/tree/main/skills/markdown-printing) · [Tüm skill’ler]({{ '/skills/' | relative_url }})
