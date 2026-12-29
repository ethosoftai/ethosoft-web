# ethosoft.org

Ethosoft'un şirket sitesi. Sade, statik bir sitedir; derleme aracı veya Node.js gerektirmez.

## Klasörler

- `public_html/`: Yayındaki sitenin kendisi. Sunucudaki `public_html` klasörüne olduğu gibi kopyalanır (gizli `.htaccess` dahil).
- `kaynak/`: Siteyi üreten betik (`build.py`) ve içerik dosyaları (`src/`).

## İçeriği değiştirmek

- Yayınlar: `kaynak/src/yayinlar.json`
- Ekip, yolculuk, kurumlar ve adresler: `kaynak/build.py` dosyasının başındaki listeler
- Görseller: `kaynak/src/g/` (yolculuk ve ekip fotoğrafları), `kaynak/src/k/` (kurum logoları)

Değişiklikten sonra siteyi yeniden üretin:

    cd kaynak
    OMER_EPOSTA=<Ömer'in e-postası> python3 build.py prod
    rm -rf ../public_html && mv out/prod ../public_html

`OMER_EPOSTA` verilmezse Ömer'in sayfasında genel iletişim adresi görünür. Önizleme için `python3 build.py onizleme` göreli bağlantılı bir kopya üretir; bu kopya sunucuya yüklenmez.

## Yayına alma

`main` dalına gönderilen her değişiklik, `.github/workflows/deploy-ftp.yml` ile `public_html/` klasörünü FTP üzerinden sunucuya yükler. Gerekli depo sırları: `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`.

Yükleme yalnızca dosya ekler ve günceller, sunucudaki eski dosyaları silmez.

## Eski adresler

- Eski yayın sayfaları (`/papers/nedoqwen/` gibi) ve kişi sayfaları (`/person/...`) aynı adreste duruyor. Eski PDF, BibTeX ve özgeçmiş dosyaları da aynı yerde.
- `/works/`, `/apps/`, `/models/`, `/experiments/`, `/conferences-workshops/` ile Ethgent ve TR-DocVQA sayfaları `.htaccess` ile kalıcı (301) olarak yeni sayfalara yönleniyor. Sunucu `.htaccess` dosyasını okumazsa aynı adreslerdeki küçük yönlendirme sayfaları devreye girer.

## Arama motorları ve yapay zekâ

`sitemap.xml`, `robots.txt` ve `llms.txt` site üretilirken kendiliğinden güncellenir. Sayfalarda schema.org yapılandırılmış verisi (kuruluş, kişiler, makaleler, Mercan, sık sorulanlar) bulunur.
