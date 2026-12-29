#!/usr/bin/env python3
"""Ethosoft sitesi üreticisi.

Kullanım:
  python3 build.py prod     -> out/prod     (ethosoft.org'a yüklenecek, temiz adresler)
  python3 build.py onizleme -> out/onizleme (Claude önizlemesi, göreli bağlantılar)

Ömer'in kişisel e-postası OMER_EPOSTA ortam değişkeninden okunur; verilmezse merhaba@ adresi kullanılır.
"""
import html, json, os, re, shutil, sys

MOD = sys.argv[1] if len(sys.argv) > 1 else "prod"
OUT = f"out/{MOD}"
SITE = "https://ethosoft.org"
BUGUN = "2026-12-14"
e = lambda v: html.escape(str(v), quote=True)

# ---------------------------------------------------------------- veri
KISILER = [
    dict(slug="omer-faruk-aksoy", ad="Ömer Faruk Aksoy", unvan="Kurucu ortak, CEO", foto="omer",
         eposta=os.environ.get("OMER_EPOSTA", "merhaba@ethosoft.org"), linkedin="https://www.linkedin.com/in/%C3%B6merfarukaksoy/",
         orcid="https://orcid.org/0009-0003-3557-9358", github=None, cv=None,
         ozet="Ethosoft'u yönetiyor; Mercan'ın ön eğitim verisi üzerinde çalışıyor.",
         bio=["Ömer Faruk Aksoy, Ethosoft'un kurucu ortağı ve CEO'su.",
              "Mercan'da ön eğitim (pretraining) için Türkçe verinin toplanması ve hazırlanması üzerinde çalışıyor.",
              "Şirketin pazarlama, idari işler ve kurumsal iletişimini yürütüyor; kurumlarla, destekçilerle ve yapay zekâ ekosistemiyle ilişkileri kuruyor."],
         alanlar=["Ön eğitim verisi", "Kurumsal iletişim", "Pazarlama", "İş geliştirme"]),
    dict(slug="nedim-mutlu-sezer", ad="Nedim Mutlu Sezer", unvan="Kurucu ortak, CTO", foto="nedim",
         eposta="nedim@ethosoft.org", linkedin="https://www.linkedin.com/in/nmsofficial/",
         orcid="https://orcid.org/0009-0001-3499-6067", github="https://github.com/NMSOfficial",
         cv="/kisiler/cv/nedim_mutlu_sezer_cv.pdf",
         ozet="Ekibin teknik yönünü belirliyor; Türkçe için yeni mimariler geliştiriyor.",
         bio=["Nedim Mutlu Sezer, Ethosoft'un kurucu ortağı ve CTO'su; ekibin teknik yönünü o belirliyor.",
              "Türkçeye özgü yeni model mimarileri üzerinde çalışıyor. Türkçenin ek yapısını gözeten NedoTokenizer'ı geliştirdi.",
              "Mercan'ın neredeyse her aşamasında yer aldı: ön eğitim verisini topladı, ince ayar (SFT) verisini hazırladı, eğitim sonrası (post-training) ve güvenlik çalışmalarını yürüttü. Kurumsal iletişimde de görev alıyor."],
         alanlar=["Model mimarileri", "Tokenizer", "Eğitim sonrası", "Güvenlik"]),
    dict(slug="yagiz-ekrem-dalar", ad="Yağız Ekrem Dalar", unvan="Kurucu ortak, Araştırma Direktörü", foto="yagiz",
         eposta="ekrem@ethosoft.org", linkedin="https://www.linkedin.com/in/yagizekremdalar/",
         orcid="https://orcid.org/0009-0009-3522-4403", github="https://github.com/Yagiz-D-Ekrem-Dolar",
         cv="/kisiler/cv/yagiz_ekrem_dalar_detailed_cv_v2.pdf",
         ozet="Ethosoft'taki araştırmaları koordine ediyor; Mercan'da SFT ve ajan yetenekleri.",
         bio=["Yağız Ekrem Dalar, Ethosoft'un kurucu ortağı ve araştırma direktörü; ekibin araştırmalarını koordine ediyor.",
              "Mercan'da ince ayar (SFT) ve ajan yetenekleri, yani modelin araç kullanıp adım adım iş yapabilmesi üzerinde çalışıyor.",
              "Kurumsal iletişim ve yatırımcı ilişkilerini yürütüyor; araştırma ve girişim çevreleriyle bağlantıları geliştiriyor."],
         alanlar=["Araştırma koordinasyonu", "İnce ayar (SFT)", "Ajan yetenekleri", "Yatırımcı ilişkileri"]),
    dict(slug="ahmet-rifat-ozturk", ad="Ahmet Rıfat Öztürk", unvan="Kurucu ortak, Mercan Ürün Lideri", foto="rifat",
         eposta="ahmetrifat@ethosoft.org", linkedin="https://www.linkedin.com/in/ahmet-r%C4%B1fat-%C3%B6zt%C3%BCrk-161896293/",
         orcid="https://orcid.org/0009-0001-2941-0412", github=None,
         cv="/kisiler/cv/Ahmet_Rifat_Ozturk_Comprehensive_CV.pdf",
         ozet="Mercan'ın ürün lideri; eğitim sonrası aşamada uzman.",
         bio=["Ahmet Rıfat Öztürk, Ethosoft'un kurucu ortağı ve Mercan'ın ürün lideri.",
              "Uzmanlık alanı eğitim sonrası aşama (post-training): bir modelin ön eğitimden sonra talimatlara uyan, işe yarar bir asistana dönüşmesi.",
              "Türkçe için yeni ve verimli model mimarileri üzerinde de çalışıyor."],
         alanlar=["Ürün", "Eğitim sonrası", "Verimli mimariler"]),
    dict(slug="feyzi-arda-salihoglu", ad="Feyzi Arda Salihoğlu", unvan="Kurucu ortak, Ses Sistemleri", foto="arda",
         eposta="feyziarda.salihoglu@ethosoft.org", linkedin="https://www.linkedin.com/in/feyzi-arda-saliho%C4%9Flu-579057386/",
         orcid="https://orcid.org/0009-0006-5841-1664", github=None, cv=None,
         ozet="Mercan'ın ses sistemleri: konuşmadan yazıya, yazıdan konuşmaya.",
         bio=["Feyzi Arda Salihoğlu, Ethosoft'un kurucu ortağı.",
              "Mercan'ın ses sistemleri üzerinde çalışıyor: konuşmayı yazıya çeviren (STT) ve yazıyı sese dönüştüren (TTS) Türkçe modeller.",
              "Amacı, Mercan'la yalnızca yazarak değil konuşarak da iletişim kurulabilmesi. Bunun için Türkçenin ses yapısına, vurgusuna ve tonlamasına uygun modeller geliştiriyor."],
         alanlar=["Konuşmadan yazıya (STT)", "Yazıdan konuşmaya (TTS)"]),
]
AD2K = {k["ad"]: k for k in KISILER}

YAYINLAR = json.load(open("src/yayinlar.json", encoding="utf-8"))
anah = lambda t: t if len(t) == 10 else (t + "-15" if len(t) == 7 else t + "-06-15")
YAYINLAR.sort(key=lambda y: anah(y["t"]), reverse=True)
AY = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
AYU = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
def tarih(t, uzun=False):
    p = t.split("-")
    if len(p) == 3: return f"{int(p[2])} {(AYU if uzun else AY)[int(p[1])-1]} {p[0]}"
    if len(p) == 2: return f"{AYU[int(p[1])-1]} {p[0]}"
    return p[0]

OLAYLAR = [
    (2025, "23–25 Mayıs 2025", "DataMedX Hackathon", "Şampiyon", "İstinye Üniversitesi'nin lise öğrencilerine açık sağlık, yapay zekâ ve veri bilimi hackathonunda birinci olduk.", 1, "datamedx"),
    (2025, "Mayıs 2025", "MostrAI Hackathon", "Jüri özel ödülü", "Team Mostra ve Mapin Data'nın düzenlediği yarışmada, 48 saat içinde verilen veriyle bir yapay zekâ modeli geliştirdik.", 0, "mostrai"),
    (2025, "2025", "TEKNOFEST Sağlıkta Yapay Zekâ Yarışması", "Türkiye üçüncülüğü ve en iyi sunum ödülü", "Kolonoskopi görüntülerinde polip bölütleme ve göğüs röntgeninde kalp büyümesi tespiti üzerinde çalıştık.", 0, "teknofest"),
    (2025, "Aralık 2025", "Başakşehir Living Lab 12. İnovasyon Yarışması", "Lise kategorisinde Türkiye ikinciliği", "Yapay zekâ tabanlı kardiyomegali erken tanı ve otomatik raporlama sistemimizle ödül aldık.", 0, "livinglab"),
    (2025, "30 Aralık 2025", "EU Code Week Hackathon Türkiye", "Türkiye birinciliği", "Yaklaşık 120 fikir arasından seçilen 11 finalist içinde birinci olduk ve Türkiye'yi Avrupa finalinde temsil etme hakkı kazandık.", 1, "eucw-turkiye"),
    (2026, "11 Mart 2026", "EU Code Week Avrupa Finali", "Jüri birinciliği", "LOOKMAN adlı mobil teleretinal karar destek sistemimizle Avrupa finalinde jüri birincisi olduk.", 1, "eucw-avrupa"),
    (2026, "28–29 Mart 2026", "TUA Astro Hackathon, İstanbul", "İstanbul birinciliği", "Türkiye Uzay Ajansı'nın 35 şehirde aynı anda düzenlediği yarışmanın İstanbul etabını kazandık.", 0, "tua-istanbul"),
    (2026, "15–17 Mayıs 2026", "DataMedX Hackathon 2", "İkincilik, 70.000 TL ödül", "İki yıldır ilk iki sırayı paylaştığımız yarışmaya döndük. Altyapımızda yetişen arkadaşlarımız da ilk hackathonlarını burada yaşadı.", 0, "datamedx2"),
    (2026, "Haziran 2026", "MindBricks Hackathon, Ankara", "Birincilik", "Yapay zekâ destekli ürün geliştirme üzerine bir günlük yarışmada birinci olduk.", 0, "mindbricks"),
    (2026, "30 Haziran – 6 Temmuz 2026", "RoboCup 2026, Incheon", "İlk uluslararası sahnemiz", "Çalışmalarımızı ilk kez Türkiye dışında, Güney Kore'de farklı ülkelerden araştırmacılara sunduk.", 0, "robocup"),
    (2026, "8–9 Eylül 2026", "TUA Astro Hackathon Türkiye Finali, Ankara", "Şampiyonlar şampiyonu", "İstanbul birinciliğimizi Türkiye finaline taşıdık ve 10 şampiyon arasından şampiyonlar şampiyonu olduk. Desteği için Asırlık Okullar Vakfı'na teşekkür ederiz.", 1, "tua-final"),
]
KURUMLAR = [("Sanayi ve Teknoloji Bakanlığı", "stb"), ("Asırlık Okullar Vakfı", "asov"), ("Bilişim Vadisi", "bilisimvadisi"), ("Terminal İstanbul", "terminal"),
            ("TÜBİTAK ULAKBİM", "ulakbim"), ("TRUBA", "truba"), ("Armelsan", "armelsan"), ("Pertevniyal Lisesi", "pertevniyal")]
SOSYAL = [("LinkedIn", "https://www.linkedin.com/company/ethos-ai-team/"), ("Instagram", "https://www.instagram.com/ethosoft/"),
          ("GitHub", "https://github.com/ethosoftai"), ("Hugging Face", "https://huggingface.co/MercanAI")]
ADRESLER = [
    dict(ad="Vadi İstanbul", satirlar=["Vadi İstanbul Park Etabı, Kemerburgaz Cd.", "D:7A Blok, Ayazağa", "34475 Sarıyer/İstanbul"],
         harita="https://www.google.com/maps/search/?api=1&query=Vadi+%C4%B0stanbul+Park+7A+Blok+Ayaza%C4%9Fa+Sar%C4%B1yer",
         ld={"@type": "PostalAddress", "streetAddress": "Vadi İstanbul Park Etabı, Kemerburgaz Cd. D:7A Blok, Ayazağa", "addressLocality": "Sarıyer", "addressRegion": "İstanbul", "postalCode": "34475", "addressCountry": "TR"}),
    dict(ad="Terminal İstanbul", satirlar=["Terminal İstanbul", "Atatürk Havalimanı, Yeşilköy", "Bakırköy/İstanbul"],
         harita="https://www.google.com/maps/search/?api=1&query=Terminal+%C4%B0stanbul+Atat%C3%BCrk+Havaliman%C4%B1",
         ld={"@type": "PostalAddress", "streetAddress": "Terminal İstanbul, Atatürk Havalimanı, Yeşilköy", "addressLocality": "Bakırköy", "addressRegion": "İstanbul", "addressCountry": "TR"}),
]
TANIM = "Ethosoft, İstanbul'da Pertevniyal Lisesi'nde kurulan bir yapay zekâ araştırma ekibidir. Türkçe dil modeli ailesi Mercan'ı geliştiriyor; dil modelleri, güvenlik ve değerlendirme üzerine yayın yapıyor."

# ---------------------------------------------------------------- adresler
def bag(hedef, kaynak):
    """hedef/kaynak: '' ana sayfa, 'mercan/' gibi klasör, ya da 'assets/x.png' gibi dosya."""
    if hedef.startswith(("http", "mailto:", "#")): return hedef
    if MOD == "prod": return "/" + hedef
    on = "../" * kaynak.count("/")
    if hedef == "" or hedef.endswith("/"): return on + hedef + "index.html"
    return on + hedef
eski = lambda yol, k: bag(yol.lstrip("/"), k)
A = lambda ad, k: bag("assets/" + ad, k)

# ---------------------------------------------------------------- yapılandırılmış veri
ORG_ID = SITE + "/#org"
def kisi_ld(k, tam=False):
    d = {"@type": "Person", "@id": f"{SITE}/person/{k['slug']}/#kisi", "name": k["ad"], "url": f"{SITE}/person/{k['slug']}/"}
    if tam:
        d.update({"jobTitle": k["unvan"], "worksFor": {"@id": ORG_ID}, "email": "mailto:" + k["eposta"],
                  "image": f"{SITE}/assets/g/{k['foto']}.jpg", "description": " ".join(k["bio"]), "knowsAbout": k["alanlar"],
                  "sameAs": [k["linkedin"]]})
    return d
ORG_LD = {"@type": "Organization", "@id": ORG_ID, "name": "Ethosoft", "alternateName": ["Ethos AI", "Ethosoft AI Team"],
          "url": SITE + "/", "logo": SITE + "/assets/icon-512.png", "email": "merhaba@ethosoft.org", "description": TANIM,
          "address": [a["ld"] for a in ADRESLER],
          "location": [{"@type": "Place", "name": a["ad"], "address": a["ld"]} for a in ADRESLER],
          "sameAs": [u for _, u in SOSYAL], "founder": [{"@id": f"{SITE}/person/{k['slug']}/#kisi"} for k in KISILER],
          "knowsAbout": ["Büyük dil modelleri", "Türkçe doğal dil işleme", "Yapay zekâ güvenliği", "Model değerlendirme"]}
SITE_LD = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Ethosoft", "inLanguage": "tr", "publisher": {"@id": ORG_ID}}
MERCAN_LD = {"@type": "SoftwareApplication", "@id": SITE + "/mercan/#mercan", "name": "Mercan", "applicationCategory": "Yapay zekâ dil modeli",
             "operatingSystem": "Web", "url": SITE + "/mercan/", "inLanguage": "tr", "publisher": {"@id": ORG_ID}, "creator": {"@id": ORG_ID},
             "sameAs": ["https://huggingface.co/MercanAI"],
             "description": "Mercan, Ethosoft'un Türkçe için geliştirdiği dil modeli ailesidir."}
def makale_ld(y):
    d = {"@type": "ScholarlyArticle", "@id": f"{SITE}/papers/{y['slug']}/#makale", "headline": y["b"][:110], "name": y["b"],
         "url": f"{SITE}/papers/{y['slug']}/", "inLanguage": "en", "datePublished": y["t"], "publisher": {"@id": ORG_ID},
         "isPartOf": {"@type": "CreativeWork", "name": y["yer"]}, "sameAs": [y["u"]]}
    d["author"] = [kisi_ld(AD2K[a]) for a in y["a"]] if y["a"] else [{"@id": ORG_ID}]
    if y.get("doi"):
        d["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI", "value": y["doi"]}
        d["sameAs"].append("https://doi.org/" + y["doi"])
    if y.get("ozet"): d["abstract"] = y["ozet"]
    return d
def kirinti(adimlar):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": ad, "item": SITE + "/" + yol} for i, (ad, yol) in enumerate(adimlar)]}

# ---------------------------------------------------------------- şablon
def sayfa(yol, baslik, aciklama, govde, ld_ek=(), kirintilar=None, aktif=None, og_tur="website", resim="assets/og.png", noindex=False):
    k = yol
    url = SITE + "/" + yol
    graph = [ORG_LD, SITE_LD, {"@type": "WebPage", "@id": url + "#sayfa", "url": url, "name": baslik, "description": aciklama,
                                "isPartOf": {"@id": SITE + "/#site"}, "inLanguage": "tr", "about": {"@id": ORG_ID}}]
    if kirintilar: graph.append(kirinti(kirintilar))
    graph += list(ld_ek)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    menu_sol = [("mercan/", "Mercan"), ("arastirma/", "Araştırma"), ("yolculuk/", "Yolculuğumuz")]
    menu_sag = [("sirket/", "Şirket"), ("iletisim/", "İletişim")]
    def li(m):
        return "".join(f'<li><a href="{bag(h, k)}"' + (' aria-current="page"' if aktif == h else "") + f'>{e(ad)}</a></li>' for h, ad in m)
    alt_link = "".join(f'<li><a href="{bag(h, k)}">{e(ad)}</a></li>' for h, ad in menu_sol + menu_sag)
    sos = "".join(f'<li><a href="{u}">{e(ad)}</a></li>' for ad, u in SOSYAL)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    adr = "".join(f'<address><b>{e(a["ad"])}</b><br>{"<br>".join(e(x) for x in a["satirlar"][1:] if x != a["ad"]) if a["ad"] == "Terminal İstanbul" else "<br>".join(e(x) for x in a["satirlar"])}</address>' for a in ADRESLER)
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_tur}"><meta property="og:site_name" content="Ethosoft"><meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(aciklama)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/{resim}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{bag('favicon.ico', k)}" sizes="any"><link rel="icon" type="image/png" href="{A('favicon-32.png', k)}">
<link rel="apple-touch-icon" href="{A('apple-touch-icon.png', k)}"><link rel="manifest" href="{bag('site.webmanifest', k)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{A('site.css', k)}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="atla" href="#icerik">İçeriğe geç</a>
<header>
<nav class="kap" id="nav" aria-label="Ana menü">
<ul>{li(menu_sol)}</ul>
<a class="marka" href="{bag('', k)}" aria-label="Ethosoft ana sayfa"><img class="logo-a" src="{A('logo.png', k)}" alt="Ethosoft" width="134" height="24"><img class="logo-k" src="{A('logo-acik.png', k)}" alt="Ethosoft" width="134" height="24"></a>
<ul>{li(menu_sag)}<li><a class="dugme" href="https://chat.ethosoft.org" style="color:var(--bg);background:var(--ink)">Mercan'ı dene</a></li></ul>
<button class="dugme ikincil menu-ac" id="menuAc" aria-expanded="false" aria-controls="nav">Menü</button>
</nav>
</header>
<main id="icerik">
{govde}
</main>
<footer>
<div class="kap">
<div class="ust">
<div><img src="{A('logo-acik.png', k)}" alt="Ethosoft" width="145" height="26" loading="lazy"><p>İnsanı merkeze alan yapay zekâ. <a href="mailto:merhaba@ethosoft.org">merhaba@ethosoft.org</a></p></div>
<div><h4>Ethosoft</h4><ul>{alt_link}</ul></div>
<div><h4>Bağlantılar</h4><ul>{sos}<li><a href="https://chat.ethosoft.org">chat.ethosoft.org</a></li></ul></div>
<div><h4>Adresler</h4>{adr}</div>
</div>
<div class="alt">© 2026 Ethosoft</div>
</div>
</footer>
<script src="{A('site.js', k)}" defer></script>
</body>
</html>
"""

MERCAN_PATH = open("src/mercan.svgpath").read().strip()
def mercan_logo(): return f'<svg viewBox="190 180 700 700" role="img" aria-label="Mercan logosu"><path fill="#B0372E" d="{MERCAN_PATH}"/></svg>'

def yayin_satir(y, k):
    yaz_ = f'<small class="yazar">{e(", ".join(y["a"]))}</small>' if y["a"] else ""
    return (f'<li data-k="{y["k"]}"><a href="{bag("papers/" + y["slug"] + "/", k)}"><time datetime="{y["t"]}">{tarih(y["t"])}</time>'
            f'<span class="b">{e(y["b"])}{yaz_}</span><span class="tur">{e(y["e"])} · {e(y["y"])}</span></a></li>')

def kisi_kart(p, k):
    return (f'<div class="kisi"><a class="kart-bag" href="{bag("person/" + p["slug"] + "/", k)}"><div class="foto">'
            f'<img src="{A("g/" + p["foto"] + ".jpg", k)}" alt="{e(p["ad"])}" loading="lazy" width="480" height="480"></div>'
            f'<b>{e(p["ad"])}</b><span>{e(p["unvan"])}</span></a></div>')

ILMEK = lambda d: f'<svg viewBox="0 0 200 200" aria-hidden="true"><path d="{d}" fill="none" stroke="#C46D5E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
KUTULAR = [("arastirma/", "Araştırma", "Yayınlarımız ve açık çalışmalarımız.", "#E9E4D8", "M30 150 C60 40 140 40 170 150 M70 150 C80 100 120 100 130 150"),
           ("yolculuk/", "Yolculuğumuz", "Yarışmalardan araştırma kültürüne.", "#DCE3DE", "M20 170 C60 170 50 100 100 100 S140 30 180 30"),
           ("sirket/", "Şirket", "Ekip, ilkeler ve kurumlar.", "#EADBD5", "M100 40 C150 40 170 90 140 120 C110 150 60 130 70 95 C80 60 130 70 120 110"),
           ("iletisim/", "İletişim", "Birlikte çalışalım.", "#E2DFEA", "M62 136 C36 122 26 94 40 70 C56 44 98 32 132 42 C162 51 178 80 166 108 C155 134 122 150 90 146 C80 145 72 142 66 138 C60 150 50 158 34 163 C46 151 54 140 56 126")]
ILKELER = [("Araştırma disiplini", "Sorunu veriyle tanımlar, varsayımları literatürle sınar, tekrarlanabilir deneylerle ilerleriz."),
           ("Güvenilir teknoloji", "Açıklanabilirlik, mahremiyet ve insan denetimi, doğruluk kadar temel bir gerekliliktir."),
           ("Açık sonuçlar", "Olumsuz sonuçları da yayımlar, bir modelin neyi yapamadığını açıkça yazarız.")]

def yaz(yol, icerik):
    p = os.path.join(OUT, yol, "index.html") if (yol == "" or yol.endswith("/")) else os.path.join(OUT, yol)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(icerik)

# ---------------------------------------------------------------- sayfalar
def ana():
    k = ""
    son = [y for y in YAYINLAR if y["k"] != "onbaski" and y["slug"] != "stability-atlas"][:4]
    kut = "".join(f'<a class="kutu" href="{bag(h, k)}"><div class="res" style="background:{r}">{ILMEK(d)}</div><h3>{e(t)}</h3><p>{e(a)}</p></a>' for h, t, a, r, d in KUTULAR)
    g = f"""
<div class="kap">
<div class="giris">
<h1><b>İnsanı merkeze alan yapay zekâ.</b> <span class="serif">Türkçe konuşan, Türkçe düşünen sistemler geliştiriyoruz.</span></h1>
</div>
<div class="video">
<video id="vid" src="{A('manifest.mp4', k)}" poster="{A('kapak.jpg', k)}" autoplay muted loop playsinline preload="metadata" aria-label="Mercan tanıtım videosu"></video>
<div class="video-k"><button id="oynat" aria-label="Videoyu duraklat"></button><button id="ses" aria-label="Sesi aç"></button></div>
</div>
<section class="bolum" aria-labelledby="mercan-b">
<div class="mercan-bant">
{mercan_logo()}
<div>
<h2 id="mercan-b">Mercan <span class="serif">bizi anlayan yapay zekâ.</span></h2>
<p>Mercan, Türkçe için geliştirdiğimiz dil modeli ailesi. Türkçeyi ek ek öğreniyor, verinizi sizde tutuyor.</p>
<div class="satir"><a class="dugme" href="https://chat.ethosoft.org">Mercan'ı dene</a><a class="dugme ikincil" href="{bag('mercan/', k)}">Mercan hakkında</a></div>
</div>
</div>
</section>
<section class="bolum" aria-labelledby="yayin-b">
<div class="bolum-bas"><h2 id="yayin-b">Son yayınlar</h2><a class="dugme ikincil" href="{bag('arastirma/', k)}">Tüm yayınlar</a></div>
<ul class="yayin">{''.join(yayin_satir(y, k) for y in son)}</ul>
</section>
<section class="bolum" aria-labelledby="tani-b">
<div class="bolum-bas"><h2 id="tani-b">Ethosoft'u tanıyın</h2></div>
<div class="kutular">{kut}</div>
</section>
</div>"""
    yaz("", sayfa("", "Ethosoft: İnsanı merkeze alan yapay zekâ", "Ethosoft, Türkçe dil modeli Mercan'ı geliştiren bir yapay zekâ araştırma ekibidir. Türkçe konuşan, Türkçe düşünen sistemler geliştiriyoruz.", g))

def mercan():
    k = "mercan/"
    sss = [("Mercan nedir?", "Mercan, Ethosoft'un Türkçe için geliştirdiği dil modeli ailesidir. Türkçe metin yazmak, bir konuyu sade dille anlatmak ve metni yeniden yazmak gibi işler için tasarlandı."),
           ("Mercan'ı nasıl denerim?", "chat.ethosoft.org adresinden tarayıcınızda deneyebilirsiniz. Modeller ayrıca Hugging Face'te MercanAI sayfasında yayımlanıyor."),
           ("Mercan neyi yapamaz?", "Güncel olayları bilmez, uzun ve çok adımlı hesaplarda hata yapabilir, kesin tarih, sayı ve kişi bilgisinde yanılabilir. Önemli bilgileri başka bir kaynaktan doğrulayın."),
           ("Mercan'ı kim geliştiriyor?", "Mercan'ı İstanbul'da Pertevniyal Lisesi'nde kurulan yapay zekâ araştırma ekibi Ethosoft geliştiriyor.")]
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sss]}
    g = f"""
<div class="kap">
<div class="sayfa-bas">
<h1>Mercan <span class="serif">bizi anlayan yapay zekâ.</span></h1>
<div><p>Türkçe için geliştirdiğimiz dil modeli ailesi. Sohbette deneyebilir, modelleri Hugging Face'ten indirebilirsiniz.</p>
<div class="satir"><a class="dugme" href="https://chat.ethosoft.org">Mercan'ı dene</a><a class="dugme ikincil" href="https://huggingface.co/MercanAI">Hugging Face</a></div></div>
</div>
<div class="video" style="margin-bottom:96px"><video src="{A('manifest.mp4', k)}" poster="{A('kapak.jpg', k)}" controls playsinline preload="none" aria-label="Mercan tanıtım videosu"></video></div>
<div class="ozlu">
<div><h3>Türkçe için</h3><p>Türkçenin ek yapısını göz önünde tutarak tasarlandı ve Türkçe veriyle eğitildi.</p></div>
<div><h3>Verimiz bizde kalır</h3><p>Kurumların kendi sunucularında çalışabilmesi için tasarlanıyor; veri dışarı çıkmaz.</p></div>
<div><h3>Açık</h3><p>Modeller, teknik raporlar ve testler herkesin inceleyebileceği biçimde yayımlanır.</p></div>
</div>
<section class="bolum">
<div class="bolum-bas"><h2>Neyi iyi yapar, neyi yapamaz</h2></div>
<div class="iki">
<div class="kart"><h3>İyi yaptıkları</h3><ul><li>Türkçe kısa metin, dilekçe ve resmî yazı</li><li>Bir konuyu sade dille anlatmak</li><li>Cümleyi yeniden yazmak, özetlemek</li></ul></div>
<div class="kart"><h3>Henüz yapamadıkları</h3><ul><li>Güncel olayları bilmek</li><li>Uzun ve çok adımlı hesaplar</li><li>Kesin tarih, sayı ve kişi bilgisi</li></ul></div>
</div>
</section>
<section class="bolum sss">
<div class="bolum-bas"><h2>Sık sorulanlar</h2></div>
{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in sss)}
</section>
</div>"""
    yaz(k, sayfa(k, "Mercan: Türkçe dil modeli | Ethosoft", "Mercan, Ethosoft'un Türkçe için geliştirdiği dil modeli ailesi. chat.ethosoft.org'da deneyin; neyi iyi yaptığını ve neyi yapamadığını okuyun.",
                 g, [MERCAN_LD, faq_ld], [("Ana sayfa", ""), ("Mercan", "mercan/")], "mercan/"))

def arastirma():
    k = "arastirma/"
    n = {t: sum(1 for y in YAYINLAR if t == "hepsi" or y["k"] == t) for t in ["hepsi", "hakemli", "atolye", "onbaski"]}
    btn = "".join(f'<button data-k="{t}" aria-pressed="{"true" if t == "hepsi" else "false"}">{ad} ({n[t]})</button>'
                  for t, ad in [("hepsi", "Tümü"), ("hakemli", "Bildiri ve dergi"), ("atolye", "Atölye"), ("onbaski", "Ön baskı")])
    liste = {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/papers/{y['slug']}/", "name": y["b"]} for i, y in enumerate(YAYINLAR)]}
    g = f"""
<div class="kap">
<div class="sayfa-bas"><h1>Araştırma <span class="serif">kanıtla sınanan fikirler.</span></h1><p>Bildiriler, dergi makaleleri ve ön baskılar. Olumsuz sonuçları da sonuç olarak yayımlıyoruz.</p></div>
<div class="suz" id="suzgec">{btn}</div>
<ul class="yayin" id="tumYayin">{''.join(yayin_satir(y, k) for y in YAYINLAR)}</ul>
</div>"""
    yaz(k, sayfa(k, "Araştırma ve yayınlar | Ethosoft", f"Ethosoft'un {len(YAYINLAR)} yayını: EMNLP 2026, COLM 2026, ISTAI 2026 ve RoboCup 2026'daki bildiri ve atölye çalışmaları ile ön baskılar.",
                 g, [liste], [("Ana sayfa", ""), ("Araştırma", "arastirma/")], "arastirma/"))

def bibtex(y):
    tr = str.maketrans("çğıöşüâÇĞİÖŞÜ", "cgiosuaCGIOSU")
    anahtar = re.sub(r"[^a-z0-9]", "", ((y["a"][0].split()[-1] if y["a"] else "ethosoft").translate(tr)).lower()) + y["t"][:4] + re.sub(r"[^a-z]", "", y["slug"].split("-")[0])
    tip = "article" if y["e"] == "Dergi makalesi" else ("misc" if y["k"] == "onbaski" else "inproceedings")
    alan = [("title", "{" + y["b"] + "}"), ("author", " and ".join(y["a"]) if y["a"] else "{Ethosoft}"), ("year", y["t"][:4]),
            ({"article": "journal", "inproceedings": "booktitle", "misc": "howpublished"}[tip], y["yer"])]
    if y.get("sayfa"): alan.append(("pages", y["sayfa"].replace("–", "--")))
    if y.get("doi"): alan.append(("doi", y["doi"]))
    alan.append(("url", y["u"]))
    return f"@{tip}{{{anahtar},\n" + ",\n".join(f"  {a} = {{{v}}}" for a, v in alan) + "\n}"

def makale(y):
    k = f"papers/{y['slug']}/"
    yazarlar = ", ".join(f'<a href="{bag("person/" + AD2K[a]["slug"] + "/", k)}">{e(a)}</a>' for a in y["a"]) if y["a"] else "Ethosoft araştırma ekibi"
    dugmeler = [f'<a class="dugme" href="{e(y["u"])}">Makaleyi aç</a>']
    if y.get("pdf"): dugmeler.append(f'<a class="dugme ikincil" href="{e(y["pdf"])}">PDF</a>')
    if y.get("doi"): dugmeler.append(f'<a class="dugme ikincil" href="https://doi.org/{e(y["doi"])}">DOI: {e(y["doi"])}</a>')
    oz = f'<h2>Özet</h2><p lang="en">{e(y["ozet"])}</p>' if y.get("ozet") else ""
    onc = ""
    o = y.get("onceki")
    if o:
        par = []
        if o.get("b"):
            bas = f'<b>{e(o["b"])}</b>'
            if o.get("u"): bas = f'<a href="{e(o["u"])}">{bas}</a>'
            par.append(f'Bu çalışmanın önceki sürümü: {bas} ({e(o["yer"])}).')
        if o.get("ek"):
            par.append(" · ".join(f'<a href="{eski(u, k)}">{e(ad)}</a>' for ad, u in o["ek"]))
        onc = f'<div class="onceki">{" ".join(par)}</div>'
    g = f"""
<div class="kap makale">
<nav class="kirinti" aria-label="Konum"><a href="{bag('arastirma/', k)}">Araştırma</a> / {e(y['e'])}</nav>
<h1 lang="en">{e(y['b'])}</h1>
<div class="meta"><span>{e(y['e'])}</span><span>{e(y['yer'])}</span><time datetime="{y['t']}">{tarih(y['t'], True)}</time></div>
<div class="yazarlar">{yazarlar}</div>
<div class="satir">{''.join(dugmeler)}</div>
<div class="ozet">{oz}
<h2>Atıf</h2>
<div class="atif"><button type="button" data-kopyala>Kopyala</button><pre>{e(bibtex(y))}</pre></div>
</div>
{onc}
</div>"""
    aciklama = (y["ozet"][:150].rsplit(" ", 1)[0] + "…") if y.get("ozet") else f"{y['e']}, {y['yer']}, {tarih(y['t'], True)}. Ethosoft araştırması."
    kisa = y["b"] if len(y["b"]) <= 70 else y["b"][:70].rsplit(" ", 1)[0] + "…"
    yaz(k, sayfa(k, f"{kisa} | Ethosoft", aciklama, g, [makale_ld(y)],
                 [("Ana sayfa", ""), ("Araştırma", "arastirma/"), (kisa, k)], "arastirma/", og_tur="article"))

def kisi(p):
    k = f"person/{p['slug']}/"
    yay = [y for y in YAYINLAR if p["ad"] in y["a"]]
    bag_l = [("E-posta", "mailto:" + p["eposta"]), ("LinkedIn", p["linkedin"])]
    bl = "".join(f'<a class="dugme ikincil" href="{e(u)}">{ad}</a>' for ad, u in bag_l if u)
    g = f"""
<div class="kap">
<nav class="kirinti" aria-label="Konum"><a href="{bag('sirket/', k)}">Şirket</a> / Ekip</nav>
<div class="kisi-bas">
<img src="{A('g/' + p['foto'] + '.jpg', k)}" alt="{e(p['ad'])}" width="480" height="480">
<div>
<h1>{e(p['ad'])}</h1>
<p class="unvan">{e(p['unvan'])}</p>
{''.join(f'<p class="bio">{e(b)}</p>' for b in p['bio'])}
<div class="etiket">{''.join(f'<span>{e(a)}</span>' for a in p['alanlar'])}</div>
<p class="not">{e(p['eposta'])}</p>
<div class="satir">{bl}</div>
</div>
</div>
<section class="bolum"><div class="bolum-bas"><h2>Ekipten diğerleri</h2></div>
<div class="ekip ekip4">{''.join(kisi_kart(q, k) for q in KISILER if q is not p)}</div></section>
</div>"""
    yaz(k, sayfa(k, f"{p['ad']}, {p['unvan']} | Ethosoft", f"{p['ad']}: {p['unvan']}. {p['ozet']}", g, [kisi_ld(p, True)],
                 [("Ana sayfa", ""), ("Şirket", "sirket/"), (p["ad"], k)], "sirket/", og_tur="profile", resim=f"assets/g/{p['foto']}.jpg"))

def yolculuk():
    k = "yolculuk/"
    blok = ""
    for yil in sorted({o[0] for o in OLAYLAR}):
        ol = "".join(f'<article class="olay"><div class="gor"><img src="{A("g/" + o[6] + ".jpg", k)}" alt="{e(o[2])}" loading="lazy"></div>'
                     f'<div><time>{e(o[1])}</time><h3>{e(o[2])}</h3><span class="sonuc{" vurgu" if o[5] else ""}">{e(o[3])}</span><p>{e(o[4])}</p></div></article>'
                     for o in OLAYLAR if o[0] == yil)
        blok += f'<div class="yil"><h2>{yil}</h2><div>{ol}</div></div>'
    g = f"""
<div class="kap">
<div class="sayfa-bas"><h1>Yolculuğumuz <span class="serif">bir lise ekibinden araştırma ekibine.</span></h1><p>Yarışmalarla başladık. Zamanla soru değişti: iyi bir proje yapabilir miyiz değil, bir projeyi ölçülebilir, sınanabilir ve açık nasıl yaparız?</p></div>
{blok}
</div>"""
    yaz(k, sayfa(k, "Yolculuğumuz | Ethosoft", "Ethosoft'un 2025'ten bugüne yarışmaları ve dönüm noktaları: DataMedX, EU Code Week Avrupa finali, TUA Astro Hackathon şampiyonluğu ve RoboCup 2026.",
                 g, [], [("Ana sayfa", ""), ("Yolculuğumuz", "yolculuk/")], "yolculuk/"))

def sirket():
    k = "sirket/"
    kur = "".join(f'<div title="{e(a)}"><img src="{A("k/" + s + ".png", k)}" alt="{e(a)}" loading="lazy"' + (' class="yuvarlak"' if s == "pertevniyal" else "") + '></div>' for a, s in KURUMLAR)
    g = f"""
<div class="kap">
<div class="sayfa-bas"><h1>Teknolojiyi mümkün olduğu için değil, <span class="serif">anlamlı olduğu için yapıyoruz.</span></h1><p>{e(TANIM)} Bazı yarışma kayıtlarında eski adımız Ethos AI ile geçiyoruz.</p></div>
<div class="ozlu">{''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in ILKELER)}</div>
<section class="bolum"><div class="bolum-bas"><h2>Ekip</h2></div><div class="ekip">{''.join(kisi_kart(p, k) for p in KISILER)}</div></section>
<section class="bolum"><div class="bolum-bas"><h2>Birlikte çalıştığımız kurumlar</h2></div><div class="kurum">{kur}</div></section>
</div>"""
    yaz(k, sayfa(k, "Şirket ve ekip | Ethosoft", TANIM, g, [kisi_ld(p, True) for p in KISILER], [("Ana sayfa", ""), ("Şirket", "sirket/")], "sirket/"))

def iletisim():
    k = "iletisim/"
    ekip = "".join(f'<li><a href="mailto:{e(p["eposta"])}"><span class="tur" style="text-align:left">{e(p["unvan"])}</span><span class="b">{e(p["ad"])}</span><span class="tur">{e(p["eposta"])}</span></a></li>' for p in KISILER)
    g = f"""
<div class="kap">
<div class="sayfa-bas"><h1>Bir fikriniz mi var? <span class="serif">Birlikte şekillendirelim.</span></h1><p>Araştırma ortaklığı, ürün geliştirme, mentorluk ya da ekibe katılmak için yazın.</p></div>
<div class="ilet">
<div class="kart"><h3>E-posta</h3><p>merhaba@ethosoft.org</p><a class="dugme" href="mailto:merhaba@ethosoft.org">E-posta gönder</a></div>
<div class="kart"><h3>Araştırma ve modeller</h3><p>Kodlarımız ve modellerimiz açık.</p><div class="satir"><a class="dugme ikincil" href="https://github.com/ethosoftai">GitHub</a><a class="dugme ikincil" href="https://huggingface.co/MercanAI">Hugging Face</a></div></div>
<div class="kart"><h3>Haberler</h3><p>Duyurularımızı LinkedIn ve Instagram'da paylaşıyoruz.</p><div class="satir"><a class="dugme ikincil" href="https://www.linkedin.com/company/ethos-ai-team/">LinkedIn</a><a class="dugme ikincil" href="https://www.instagram.com/ethosoft/">Instagram</a></div></div>
</div>
<section class="bolum"><div class="bolum-bas"><h2>Ofislerimiz</h2></div>
<div class="iki">{''.join(f'<div class="kart"><h3>{e(a["ad"])}</h3><address>{"<br>".join(e(x) for x in a["satirlar"])}</address><p style="margin-top:20px"><a class="dugme ikincil" href="{e(a["harita"])}">Haritada aç</a></p></div>' for a in ADRESLER)}</div></section>
<section class="bolum"><div class="bolum-bas"><h2>Ekiple doğrudan</h2></div><ul class="yayin">{ekip}</ul></section>
</div>"""
    cp = {"@type": "ContactPage", "url": SITE + "/iletisim/", "mainEntity": {"@id": ORG_ID}}
    yaz(k, sayfa(k, "İletişim | Ethosoft", "Ethosoft ile iletişim: merhaba@ethosoft.org. Araştırma ortaklığı, ürün geliştirme ve ekibe katılmak için yazın.",
                 g, [cp], [("Ana sayfa", ""), ("İletişim", "iletisim/")], "iletisim/"))

def bulunamadi():
    g = f"""<div class="kap bulunamadi"><h1>Bu sayfa burada değil.</h1><p class="not" style="font-size:17px">Adres değişmiş olabilir. Aşağıdan devam edebilirsiniz.</p>
<div class="satir" style="margin-top:24px"><a class="dugme" href="{bag('', '')}">Ana sayfa</a><a class="dugme ikincil" href="{bag('arastirma/', '')}">Araştırma</a><a class="dugme ikincil" href="{bag('mercan/', '')}">Mercan</a></div></div>"""
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(sayfa("404.html", "Sayfa bulunamadı | Ethosoft", "Aradığınız sayfa bulunamadı.", g, noindex=True))

# ---------------------------------------------------------------- eski adresler
YONLENDIR = {"papers/": "arastirma/", "papers/Ethgent/": "arastirma/", "papers/tr-docvqa-synth/": "arastirma/",
             "works/": "arastirma/", "apps/": "mercan/", "models/": "arastirma/", "experiments/": "arastirma/",
             "conferences-workshops/": "yolculuk/", "conferences-workshops/colm/": "arastirma/", "conferences-workshops/south-korea/": "yolculuk/",
             "person/remzi-oz/": "sirket/", "person/": "sirket/"}
for s in ["epilepsy-early-warning-system", "explainable-cardiomegaly-screening", "colonoscopy-polyp-segmentation", "ultrasound-heart-failure-assessment",
          "protein-mutation-and-drug-screening", "mody2-variant-classification", "fundus-and-oct-eye-analysis", "ai-digital-stethoscope",
          "neuropathy-and-myopathy-emg-analysis", "traffic-aware-eco-routing", "ai-english-exam-evaluation", "studium-ai-study-coach",
          "context-aware-cyberbullying-protection", "machine-learning-for-collider-events", "ai-music-scoring", "dart-rift",
          "lunar-image-enhancement", "nedotokenizer"]:
    YONLENDIR[f"works/{s}/"] = "arastirma/"
YONLENDIR["models/qwen3-research-reasoning-json-rl/"] = "arastirma/"
YONLENDIR["experiments/risk-routed-heterogeneous-kv-memory/"] = "arastirma/"

def yonlendirmeler():
    kural = [f"RewriteRule ^{re.escape(a.rstrip('/'))}/?$ /{b} [R=301,L,NE]".replace("\\-", "-") for a, b in sorted(YONLENDIR.items(), key=lambda x: -len(x[0]))]
    ht = f"""DirectoryIndex index.html
Options -Indexes
ErrorDocument 404 /404.html
AddDefaultCharset utf-8

<IfModule mod_rewrite.c>
RewriteEngine On
# http -> https, www -> ethosoft.org
RewriteCond %{{HTTPS}} off [OR]
RewriteCond %{{HTTP_HOST}} ^www\\. [NC]
RewriteRule ^(.*)$ https://ethosoft.org/$1 [R=301,L,NE]

# Eski site adresleri -> yeni sayfalar (kalıcı)
{chr(10).join(kural)}
RewriteRule ^papers/models/ /arastirma/ [R=301,L,NE]
RewriteRule ^(basarilarimiz|partnerlerimiz|logolar)/ /yolculuk/ [R=301,L,NE]

RewriteRule (^|/)\\.git(?:/|$) - [F,L,NC]
</IfModule>

<FilesMatch "^(\\.env|\\.gitignore|\\.cpanel\\.yml|config\\.php|composer\\.(json|lock)|package(-lock)?\\.json)$">
Require all denied
</FilesMatch>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
<FilesMatch "\\.(css|js|png|jpg|jpeg|webp|svg|ico|mp4)$">
Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
<FilesMatch "\\.html$">
Header set Cache-Control "public, max-age=600"
</FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml text/plain application/xml
</IfModule>
"""
    open(os.path.join(OUT, ".htaccess"), "w").write(ht)
    for a, b in YONLENDIR.items():
        yerel = bag(b, a)
        yaz(a, f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Taşındı | Ethosoft</title>
<link rel="canonical" href="{SITE}/{b}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={yerel}">
</head><body><p>Bu sayfa taşındı: <a href="{yerel}">{SITE}/{b}</a></p></body></html>""")

# ---------------------------------------------------------------- teknik dosyalar
SAYFALAR = ["", "mercan/", "arastirma/", "yolculuk/", "sirket/", "iletisim/"] + [f"papers/{y['slug']}/" for y in YAYINLAR] + [f"person/{p['slug']}/" for p in KISILER]
def teknik():
    onc = {"": "1.0", "mercan/": "0.9", "arastirma/": "0.9"}
    sm = "".join(f"<url><loc>{SITE}/{s}</loc><lastmod>{BUGUN}</lastmod><priority>{onc.get(s, '0.7')}</priority></url>\n" for s in SAYFALAR)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"""# Ethosoft: arama motorlarına ve yapay zekâ tarayıcılarına açık.
User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")
    ll = [f"# Ethosoft\n\n> {TANIM}\n",
          "Ethosoft (bazı yarışma kayıtlarında eski adıyla Ethos AI) Türkçe dil modeli ailesi Mercan'ı geliştirir. Mercan chat.ethosoft.org adresinde denenebilir; modeller huggingface.co/MercanAI'de yayımlanır. İletişim: merhaba@ethosoft.org.\n",
          "In English: Ethosoft is an AI research team founded at Pertevniyal High School in Istanbul, Türkiye. It builds Mercan, a family of Turkish language models, and publishes research on language models, safety and evaluation (EMNLP 2026, COLM 2026 workshops).\n",
          "## Sayfalar\n",
          f"- [Mercan]({SITE}/mercan/): Mercan'ın ne olduğu, neyi iyi yaptığı ve neyi yapamadığı, sık sorulanlar.",
          f"- [Araştırma]({SITE}/arastirma/): Tüm yayınlar.",
          f"- [Yolculuğumuz]({SITE}/yolculuk/): 2025-2026 yarışmaları ve dönüm noktaları.",
          f"- [Şirket]({SITE}/sirket/): Tanım, ilkeler, ekip ve birlikte çalışılan kurumlar.",
          f"- [İletişim]({SITE}/iletisim/)\n",
          "## Ekip (beşi de kurucu ortak)\n"]
    ll += [f"- [{p['ad']}]({SITE}/person/{p['slug']}/): {p['unvan']}. {p['ozet']}" for p in KISILER]
    ll += ["\n## Adresler\n"] + [f"- {a['ad']}: {', '.join(a['satirlar'])}" for a in ADRESLER]
    ll += ["\n## Bağlantılar\n"] + [f"- [{ad}]({u})" for ad, u in SOSYAL] + ["- [Mercan'ı dene](https://chat.ethosoft.org)"]
    ll += ["\n## Yayınlar\n"]
    ll += [f"- [{y['b']}]({SITE}/papers/{y['slug']}/): {y['e']}, {y['y']}, {tarih(y['t'], True)}." + (f" DOI: {y['doi']}." if y.get("doi") else "") for y in YAYINLAR]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(ll) + "\n")
    open(os.path.join(OUT, "site.webmanifest"), "w").write(json.dumps({"name": "Ethosoft", "short_name": "Ethosoft",
        "icons": [{"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#FAF9F5", "background_color": "#FAF9F5", "display": "browser"}))

def varliklar():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for d in ["g", "k"]: shutil.copytree(f"src/{d}", os.path.join(OUT, "assets", d), dirs_exist_ok=True)
    for f in ["logo.png", "logo-acik.png", "kapak.jpg", "manifest.mp4", "favicon-32.png", "apple-touch-icon.png", "icon-512.png", "og.png"]:
        shutil.copy(f"src/{f}", os.path.join(OUT, "assets", f))
    shutil.copy("src/favicon.ico", os.path.join(OUT, "favicon.ico"))
    shutil.copytree("src/eski", OUT, dirs_exist_ok=True)  # eski PDF, BibTeX, özgeçmiş ve Google doğrulama dosyası aynı adreste kalır
    open(os.path.join(OUT, "assets", "site.css"), "w").write(open("src/base.css").read() + open("src/ek.css").read())
    shutil.copy("src/site.js", os.path.join(OUT, "assets", "site.js"))

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    varliklar(); ana(); mercan(); arastirma(); yolculuk(); sirket(); iletisim()
    for y in YAYINLAR: makale(y)
    for p in KISILER: kisi(p)
    bulunamadi(); yonlendirmeler(); teknik()
    print("tamam:", OUT, len(SAYFALAR), "sayfa,", len(YONLENDIR), "yönlendirme")
