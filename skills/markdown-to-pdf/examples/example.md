---
title: Markdown to PDF örneği
lang: tr
---
# Markdown to PDF

Bu örnek, ortak Jekyll şablonuyla aynı belgeden HTML ve PDF üretimini gösterir.

## Türkçe karakterler

İstanbul, Iğdır, Çanakkale, Şanlıurfa ve Gölcük. Küçük harfler: ı, i, ç, ğ, ö, ş, ü.

**Kalın metin**, *vurgulu metin* ve [Jekyll belgelerine bağlantı](https://jekyllrb.com/docs/) birlikte kullanılabilir.

## Listeler

1. Markdown kaynağını hazırlayın.
2. Ortak şablonla HTML üretin.
3. Aynı HTML'den PDF oluşturun.

- Başlıklar ve paragraflar korunur.
- Kod blokları okunur kalır.
- Tablolar sayfa genişliğine uyar.

## Tablo

| Özellik | Girdi | Çıktı |
|:---|:---|:---|
| Dil | Türkçe, UTF-8 | Ç, Ğ, İ, Ö, Ş, Ü |
| Biçim | Markdown | HTML ve PDF |
| Şablon | Jekyll ve ortak CSS | A4 sayfa düzeni |

## Kod bloğu

```python
def merhaba(ad):
    return f"Merhaba, {ad}!"

print(merhaba("Dünya"))
```

> Şablon, HTML ve PDF için aynı yazı stillerini kullanır.

## İkinci düzey başlık

### Üçüncü düzey başlık

Kaynakta geçen `{{ bu_bir_ornektir }}` ifadesi çalıştırılmaz; metin olarak kalır.
