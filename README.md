# Çekim ve Sahne Kayıt Defteri

**GEP1316 Kodlama Okuryazarlığı – Ödev 4** kapsamında geliştirilen komut satırı uygulaması.

## Uygulama Ne İşe Yarar?
Bir animasyon, tasarım veya kısa film üretim ekibinin sahne ve çekim kayıtlarını tutmasını sağlar. Her kayıt; **sahne adı** (`sahne`), **tarih** (`YYYY-AA-GG`) ve **dakika cinsinden süre** (`sure_dk`) alanlarından oluşan bir sözlük (`dict`) olarak tutulur ve tüm kayıtlar bir liste (`list`) içinde saklanır.

## Özellikler
- **Kayıt Ekleme:** Boş alan, tarih biçimi (`YYYY-AA-GG`) ve sayısal süre (`float`, virgül/nokta uyumlu) kontrolü ile yeni kayıt ekler.
- **Kayıt Listeleme:** Tüm kayıtları hizalı sütunlar halinde ekrana yazdırır.
- **Tarihe Göre Filtreleme:** Belirtilen başlangıç tarihinden (`>=`) sonraki kayıtları listeler.
- **Özet İstatistik:** Toplam kayıt sayısını, toplam süreyi, ortalama süreyi ve en uzun çekimi hesaplar.
- **Menü Döngüsü:** Kullanıcı çıkış yapana kadar `while` döngüsüyle çalışır ve geçersiz seçimlerde kullanıcıyı uyarır.

## Çalıştırma
Terminalde proje klasörüne girip şu komutu çalıştırın:

```bash
python3 kayit_defteri.py