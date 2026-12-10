#!/usr/bin/env python3
"""Build the static Jiayang site. Run: python3 scripts/build.py"""
import csv, json, re, sys
import html as H
from pathlib import Path
from urllib.parse import quote as urlquote

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C

ROOT = Path(__file__).resolve().parents[1]
SRC = Path("/tmp/jy/jiayang-design/src/img")
IMG = ROOT / "images"
PAGES = []
USES = []
META = {}

POS = {
    "center center": "pos-center",
    "center 42%": "pos-story",
    "center 40%": "pos-story",
    "center 30%": "pos-high",
    "left center": "pos-left",
    "50% 50%": "pos-hero",
}
RATIO_LABEL = {
    "ratio-43": "4/3",
    "ratio-45": "4/5",
    "ratio-11": "1/1",
    "ratio-32": "3/2",
    "ratio-21": "2.1/1",
    "ratio-auto": "fills the panel (cover)",
}

def ah(s):
    return (s or "").replace("&", "&amp;").replace('"', "&quot;")

def T(tag, en, zh, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-zh="{ah(zh)}">{en}</{tag}>'

def find_src(sid):
    for ext in ("jpg", "jpeg", "png"):
        p = SRC / f"sitefiles2075_{sid}.{ext}"
        if p.exists():
            return p
    raise SystemExit(f"missing source image {sid}")

def add_meta(key, sid, alt_en, alt_zh, rec_w, rec_h, aspect, fit, pos, note, load="lazy", master="jpg"):
    META[key] = dict(sid=sid, alt_en=alt_en, alt_zh=alt_zh, rec_w=rec_w, rec_h=rec_h,
                     aspect=aspect, fit=fit, pos=pos, note=note, load=load, master=master,
                     w=0, h=0)

def prepare_images():
    IMG.mkdir(exist_ok=True)
    for row in C.IMAGES:
        key, sid, _ext, alt_en, alt_zh, rw, rh, aspect, fit, pos, note, load = row
        master = "png" if key == "logo-jiayang" else "jpg"
        add_meta(key, sid, alt_en, alt_zh, rw, rh, aspect, fit, pos, note, load, master)
    for slug, ids in C.PROJECT_FILES.items():
        alt_en, alt_zh = C.PROJECT_ALTS[slug]
        for i, sid in enumerate(ids, 1):
            add_meta(
                f"project-{slug}-{i:02d}", sid,
                f"{alt_en}, photograph {i}", f"{alt_zh}，第{i}张",
                1200, 1500, "4/5", "cover", "center center",
                f"Project gallery {slug}. Watermarked source {sid}.",
            )
    # The published archive already contains images/. The design source
    # folder is not part of that archive, so a trial rebuild keeps those files.
    use_shipped = not SRC.exists()
    for key, m in META.items():
        if use_shipped:
            dest = IMG / ("logo.png" if m["master"] == "png" else f"{key}.jpg")
            if not dest.exists():
                raise SystemExit(f"missing shipped image {dest.name}")
            with Image.open(dest) as im:
                m["w"], m["h"] = im.size
            m["file"] = dest.name
            continue
        im = Image.open(find_src(m["sid"]))
        if m["master"] == "png":
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGBA")
            im.thumbnail((m["rec_w"], m["rec_h"]))
            dest = IMG / "logo.png"
            im.save(dest, "PNG", optimize=True)
            m["file"] = "logo.png"
            m["w"], m["h"] = im.size
            continue
        if im.mode != "RGB":
            im = im.convert("RGB")
        dest = IMG / f"{key}.jpg"
        im.save(dest, "JPEG", quality=82, optimize=True)
        im.save(IMG / f"{key}.webp", "WEBP", quality=76, method=4)
        m["file"] = f"{key}.jpg"
        m["w"], m["h"] = im.size

def use(key, page, where, ratio):
    m = META[key]
    USES.append(dict(file=m["file"], page=page, where=where, w=m["w"], h=m["h"],
                      rec=f"{m['rec_w']}x{m['rec_h']}", aspect=RATIO_LABEL.get(ratio, m["aspect"]),
                      fit=m["fit"], pos=m["pos"], note=m["note"]))
    if m["master"] == "jpg":
        USES.append(dict(file=m["file"].replace(".jpg", ".webp"), page=page, where=where + " (webp)",
                          w=m["w"], h=m["h"], rec=f"{m['rec_w']}x{m['rec_h']}",
                          aspect=RATIO_LABEL.get(ratio, m["aspect"]), fit=m["fit"], pos=m["pos"],
                          note="Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py."))

def fig(key, page, where, tone="dark", ratio="ratio-43", cls=""):
    m = META[key]
    use(key, page, where, ratio)
    pos = POS.get(m["pos"], "pos-center")
    fit = "fit-contain" if m["fit"] == "contain" else "fit-cover"
    loading = "eager" if m["load"] == "eager" else "lazy"
    pri = ' fetchpriority="high"' if loading == "eager" else ""
    return (
        f'<figure class="ph {tone} {ratio} {fit} {pos} {cls}">'
        f'<picture><source srcset="images/{key}.webp" type="image/webp">'
        f'<img src="images/{key}.jpg" alt="{ah(m["alt_en"])}" data-zh-alt="{ah(m["alt_zh"])}" '
        f'width="{m["w"]}" height="{m["h"]}" loading="{loading}" decoding="async"{pri}></picture>'
        f'</figure>'
    )

def pending(tone, ratio, en, zh):
    return (
        f'<figure class="ph pending {tone} {ratio}">'
        f'<figcaption><b data-zh="待确认">Pending confirmation</b>'
        f'<span data-zh="{ah(zh)}">{en}</span></figcaption></figure>'
    )

NAV = [
    ("products.html", "products", "Products", "产品"),
    ("custom.html", "custom", "Custom", "定制"),
    ("projects.html", "projects", "Projects", "案例"),
    ("wholesale.html", "wholesale", "Trade", "批发"),
    ("shipping.html", "shipping", "Shipping", "运输"),
    ("about.html", "about", "About", "关于"),
    ("quote.html", "quote", "Contact", "联系"),
]

def current_of(filename):
    if filename == "index.html":
        return "index"
    if filename.startswith("category-") or filename.startswith("product-") or filename == "products.html":
        return "products"
    if filename.startswith("project"):
        return "projects"
    return filename.replace(".html", "")

def nav(filename):
    cur = current_of(filename)
    home = filename == "index.html"
    items = [
        ("products.html", "products", "Products", "产品"),
        ("#custom" if home else "custom.html", "custom", "Custom", "定制"),
        ("#projects" if home else "projects.html", "projects", "Projects", "案例"),
        ("#about" if home else "about.html", "about", "About", "关于"),
        ("quote.html", "quote", "Contact", "联系"),
    ]
    links = []
    for href, key, en, zh in items:
        aria = ' aria-current="page"' if key == cur else ""
        links.append(f'<a href="{href}"{aria} data-zh="{ah(zh)}">{en}</a>')
    return f'''<header class="nav"><div class="in">
<a class="brand" href="index.html" aria-label="Jiayang Sculpture"><span class="seal" aria-hidden="true"><b>嘉</b><b>阳</b></span><span>Jiayang Sculpture <small>嘉阳园林雕塑</small></span></a>
<nav class="links" aria-label="Main">{"".join(links)}</nav>
<div class="nav-r"><div class="lang" role="group" aria-label="Language"><button type="button" data-l="en" aria-pressed="true">EN</button><button type="button" data-l="zh" aria-pressed="false">中文</button></div>
<a class="btn ink sm" href="quote.html" data-zh="获取报价">Get a quote</a></div>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</div></header>'''

def footer():
    return f'''<footer class="ink-stone"><div class="wrap"><div class="top"><span class="seal" aria-hidden="true"><b>嘉</b><b>阳</b></span>
<p data-zh="曲阳县嘉阳园林雕塑有限公司。2019 年成立于河北省保定市曲阳县，集设计、生产、销售、安装于一体。">Quyang Jiayang Garden Sculpture Co., Ltd. Founded in 2019 in Quyang County, Baoding, Hebei. Design, production, sales and installation.</p>
<p class="addr" data-zh="{ah(C.ADDR_ZH)}">{C.ADDR_EN}<br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a> · <a href="tel:{C.PHONE_TEL}">{C.PHONE_DISPLAY}</a></p></div>
<div class="chisel" role="presentation"></div>
<div class="bot"><span>© 2026 Quyang Jiayang Garden Sculpture Co., Ltd. <span data-zh="保留所有权利。">All rights reserved.</span></span>
<span><a href="products.html" data-zh="产品">Products</a> &nbsp;|&nbsp; <a href="projects.html" data-zh="案例">Projects</a> &nbsp;|&nbsp; <a href="wholesale.html" data-zh="批发">Trade</a> &nbsp;|&nbsp; <a href="shipping.html" data-zh="运输">Shipping</a> &nbsp;|&nbsp; <a href="returns.html" data-zh="退换">Returns</a> &nbsp;|&nbsp; <a href="quote.html" data-zh="联系">Contact</a><br>
<!-- TODO: replace these # links with the company profiles -->
<a href="#" rel="nofollow">YouTube</a> &nbsp;|&nbsp; <a href="#" rel="nofollow">Instagram</a> &nbsp;|&nbsp; <a href="#" rel="nofollow">Pinterest</a> &nbsp;|&nbsp; <a href="#" rel="nofollow">TikTok</a></span></div></div></footer>'''

LD = {
    "@context": "https://schema.org",
    "@type": ["Organization", "LocalBusiness"],
    "name": "Quyang Jiayang Garden Sculpture Co., Ltd.",
    "alternateName": "曲阳县嘉阳园林雕塑有限公司",
    "url": C.SITE_URL,
    "logo": C.SITE_URL + "/images/logo.png",
    "image": C.SITE_URL + "/images/hero-stainless-teardrop.jpg",
    "email": C.EMAIL,
    "telephone": "+86-18203128981",
    "foundingDate": "2019",
    "description": "Sculpture workshop in Quyang County, Hebei, China. Design, production, sales and installation of garden and landscape sculpture, stainless steel and fiberglass sculpture, landscape features, landmark pylons, cultural-tourism signage, and commemorative monuments for cities, parks and scenic areas.",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "West of Mayang Village, Luzhuangzi Township, inside the Modern Sculpture Industrial Park",
        "addressLocality": "Quyang County",
        "addressRegion": "Hebei",
        "addressCountry": "CN",
    },
}

def head(title_en, title_zh, desc_en, desc_zh, path, og, canonical=None, extra=""):
    url = canonical or (C.SITE_URL.rstrip("/") + "/" + ("" if path == "index.html" else path))
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title data-zh="{ah(title_zh)}">{title_en}</title>
<meta name="description" content="{ah(desc_en)}" data-zh-content="{ah(desc_zh)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Jiayang Sculpture">
<meta property="og:locale" content="en_AU">
<meta property="og:locale:alternate" content="zh_CN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{ah(title_en)}" data-zh-content="{ah(title_zh)}">
<meta property="og:description" content="{ah(desc_en)}" data-zh-content="{ah(desc_zh)}">
<meta property="og:image" content="{C.SITE_URL}/images/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,500&family=Noto+Serif+SC:wght@400;500;700;900&family=Noto+Sans+SC:wght@400;500&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/theme.css">
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>
<!-- TODO: Google Analytics 4. Replace G-XXXXXXXX and uncomment.
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXX"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-XXXXXXXX');</script>
-->
<!-- TODO: Google Ads conversion. Replace AW-XXXXXXXX/YYYYYYYY and fire it after a successful quote.
<script>gtag('event','conversion',{{'send_to':'AW-XXXXXXXX/YYYYYYYY'}});</script>
-->
<script>try{{var l=localStorage.getItem('jy-lang');if(l==='zh')document.documentElement.lang='zh';}}catch(e){{}}</script>
{extra + chr(10) if extra else ""}</head>'''

SEAL_SVG = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2.6"/></filter></svg>'

def page(filename, title_en, title_zh, desc_en, desc_zh, body, og="hero-stainless-teardrop.jpg", priority="0.6", home=False, canonical=None, extra_head=""):
    cls = ' class="home"' if home else ""
    html = head(title_en, title_zh, desc_en, desc_zh, filename, og, canonical=canonical, extra=extra_head) + f"<body{cls}>\n{SEAL_SVG}\n{nav(filename)}\n<main>\n{body}\n</main>\n{footer()}\n<script src=\"js/site.js\"></script></body></html>\n"
    (ROOT / filename).write_text(html, encoding="utf-8")
    PAGES.append((filename, priority))

def qlink(cat, en=None, zh=None):
    href = f"quote.html?category={cat}"
    if en:
        href += "&item=" + urlquote(en) + "&item_zh=" + urlquote(zh or en)
    return href

def cat_by(i):
    return next(c for c in C.CATEGORIES if c["id"] == i)

def product_card(p, i, page_name):
    d = " d" if i % 5 in (1, 4) else ""
    tone = "dark" if d else "light"
    flag = T("span", "Photo stand-in", "图片为暂代", "flag") if p["standin"] else ""
    mat_cls = "mat tbc" if p["material_en"] == "To be confirmed" else "mat"
    return f'''<article class="card{d}" data-cat="{p["cat"]}">
{T("h3", p["en"], p["zh"])}
{T("p", "Size customizable", "尺寸可定制")}
<span class="{mat_cls}" data-zh="{ah(p["material_zh"])}">{p["material_en"]}</span>
{flag}
<div class="btns"><a class="btn pri" href="product-{p["slug"]}.html" data-zh="了解更多">Learn more</a>
<a class="btn sec" href="{qlink(p["cat"], p["en"], p["zh"])}" data-zh="获取报价">Get a quote</a></div>
{fig(p["images"][0], page_name, "Product card", tone, "ratio-43")}
</article>'''

def img(key, page, where, ratio="ratio-43", alt_en="", alt_zh="", extra=""):
    use(key, page, where, ratio)
    m = META[key]
    alt = alt_en or m["alt_en"]
    zalt = alt_zh or m["alt_zh"]
    return f'<img src="images/{m["file"]}" alt="{ah(alt)}" data-zh-alt="{ah(zalt)}" width="{m["w"]}" height="{m["h"]}" {extra}>'

def home():
    body = f'''
<section class="hero" aria-label="Tradition and future">
<h1 class="sr" data-zh="传统，亲手雕琢。未来，精工锻造。">Tradition carved. Future forged.</h1>
<div class="panel l"><div class="pic">{img("category-monuments-standin", "index.html", "Hero, left stone arch", "ratio-32", "White stone figure sculpture on a rock face", "岩壁上的白色石材人物雕塑", 'data-par="-0.04"')}</div>
<p class="hl dust" data-split aria-hidden="true" data-zh="传统，<br>亲手雕琢。">Tradition<br>carved.</p></div>
<div class="panel r"><div class="pic sheen">{img("hero-stainless-teardrop", "index.html", "Hero, right stainless steel", "ratio-32", "Mirror-polished stainless steel sculpture", "镜面抛光的不锈钢雕塑", 'data-par="-0.04"')}</div>
<p class="hl dust" data-split aria-hidden="true" data-d="350" data-zh="未来，<br>精工锻造。">Future<br>forged.</p></div>
<div class="bar l"><p class="note" data-zh="曲阳雕刻之乡，石材雕塑。">Stone sculpture, carved in Quyang.</p><a class="btn line sm" href="products.html" data-zh="浏览产品">Browse products</a></div>
<div class="bar r"><p class="tag" data-zh="不锈钢与玻璃钢，按您的尺寸定制。">Stainless steel and fiberglass, made to your size.</p><a class="btn ink sm" href="quote.html" data-zh="获取免费报价">Get a free quote</a></div>
<span class="seam" aria-hidden="true"></span>
</section>
<section class="statement stone" id="about-us"><div class="ghost" aria-hidden="true" data-par="-0.12">曲阳</div><div class="wrap">
<h2 class="dust" data-split data-zh="一家工厂，设计、生产、销售、安装一站完成。">One factory. Design, production, sales and installation.</h2>
<p class="lede rv" data-zh="我们位于河北曲阳，中国著名的“雕刻之乡”。">We work from Quyang County in Hebei, known in China as the hometown of carving.</p>
<div class="chisel rv" role="presentation"></div>
<div class="facts rv">
<div><b>2019</b><span data-zh="成立年份">Founded</span></div>
<div><b data-zh="河北曲阳">Quyang, Hebei</b><span data-zh="保定市曲阳县">Baoding</span></div>
<div><b data-zh="500 万元">RMB 5 million</b><span data-zh="注册资本">Registered capital</span></div>
<div><b data-zh="石材 · 不锈钢 · 玻璃钢">Stone, stainless steel, fiberglass</b><span data-zh="三大材质">Our materials</span></div></div></div></section>
<section class="sec stone-deep" id="products" aria-label="In stone"><div class="wrap">
<div class="head"><h2 class="dust" data-split data-zh="石雕">In stone</h2><p class="lede rv" data-zh="曲阳石雕传统，按您的图纸与尺寸雕刻。">The Quyang carving tradition, cut to your drawing and size.</p></div>
<div class="grid4">
<article class="stile rv"><div class="ph">{img("category-garden-phoenix", "index.html", "Garden and landscape card", "ratio-34", extra='data-par="-0.05" style="object-position:50% 40%"')}<span class="mat seal-mini" aria-hidden="true">石</span></div>
<h3 data-zh="园林景观雕塑">Garden &amp; Landscape</h3><p data-zh="让花园有灵魂的雕塑。">Sculpture that makes the garden.</p><a class="more" href="products.html?cat=garden" data-zh="了解更多">Explore</a></article>
<article class="stile rv"><div class="ph">{img("project-ningdu-02", "index.html", "Monuments card (closest existing work, stand-in)", "ratio-34", "Equestrian sculpture at Ningdu, used as the monuments image until a monument photograph is supplied", "宁都的骑马雕塑。纪念碑专用照片到位之前，以此暂代", extra='data-par="-0.05" style="object-position:50% 35%"')}<span class="mat seal-mini" aria-hidden="true">石</span></div>
<h3 data-zh="纪念碑">Monuments</h3><p data-zh="城市、园区与景区的纪念碑和纪念雕塑。">Civic, park and scenic-area monuments.</p><a class="more" href="products.html?cat=monuments" data-zh="了解更多">Explore</a></article>
<article class="stile rv"><div class="ph">{img("project-baotou-01", "index.html", "Architectural stone card", "ratio-34", extra='data-par="-0.05" style="object-position:50% 55%"')}<span class="mat seal-mini" aria-hidden="true">石</span></div>
<h3 data-zh="建筑装饰石材">Architectural Stone</h3><p data-zh="罗马柱、壁炉与雕刻细节。">Columns, fireplaces, carved detail.</p><a class="more" href="products.html?cat=architectural" data-zh="了解更多">Explore</a></article>
<article class="stile rv"><div class="ph">{img("project-chamdo-01", "index.html", "Religious and figure card", "ratio-34", extra='data-par="-0.05" style="object-position:50% 45%"')}<span class="mat seal-mini" aria-hidden="true">石</span></div>
<h3 data-zh="宗教与人物雕像">Religious &amp; Figure Statues</h3><p data-zh="按您的参考图雕刻人物与神像。">Figures carved from your reference.</p><a class="more" href="products.html?cat=religious" data-zh="了解更多">Explore</a></article>
</div></div></section>
<section class="sec steel-dark" aria-label="In steel"><div class="wrap">
<div class="head"><h2 class="dust" data-split data-zh="不锈钢艺术">In steel</h2><p class="lede rv" data-zh="镜面与拉丝不锈钢、玻璃钢，任意造型。">Polished stainless steel and fiberglass, formed to any shape.</p></div>
<div class="chisel rv" role="presentation"></div>
<div class="grid2">
<article class="scard rv"><div class="ph sheen">{img("category-steel-ribbon", "index.html", "Stainless steel card", "ratio-34", extra='data-par="-0.05" style="object-position:50% 45%"')}<span class="mat plate" data-zh="不锈钢">stainless steel</span></div>
<div><h3 data-zh="不锈钢与玻璃钢">Stainless Steel &amp; Fiberglass</h3><p data-zh="不锈钢与玻璃钢，任意造型。">Polished steel and fiberglass, any form.</p><a class="more" href="products.html?cat=steel" data-zh="了解更多">Explore</a></div></article>
<article class="scard rv"><div class="ph sheen">{img("category-signage-pylon", "index.html", "Signage card", "ratio-34", extra='data-par="-0.05" style="object-position:50% 40%"')}<span class="mat plate" data-zh="地标标识">landmark sign</span></div>
<div><h3 data-zh="景观小品与标识">Landscape Features &amp; Signage</h3><p data-zh="精神堡垒、景观小品与文旅标识。">Landmarks, features and wayfinding.</p><a class="more" href="products.html?cat=signage" data-zh="了解更多">Explore</a></div></article>
</div></div></section>
<section class="story steel-light" id="custom" aria-label="Your idea, made real"><div class="pin">
<div class="sframe sheen"><div class="sl on">{img("about-workshop-frame", "index.html", "Story 1, steel framework", "ratio-34")}<span class="tag" data-zh="车间里的不锈钢骨架">Steel framework, in the workshop</span></div>
<div class="sl">{img("about-fitup-teardrop", "index.html", "Story 2, fabrication", "ratio-34")}<span class="tag" data-zh="车间制作">Fabrication, in the workshop</span></div>
<div class="sl">{img("story-workshop", "index.html", "Story 3, shaping steel", "ratio-34")}<span class="tag" data-zh="钢材塑形">Shaping a steel piece</span></div>
<div class="sl">{img("project-xiyu-01", "index.html", "Story 4, installed on site", "ratio-34")}<span class="tag" data-zh="现场安装">Installed on site</span></div></div>
<div class="sright"><h2 class="dust" data-split data-zh="把您的创意变成现实。">Your idea, made real.</h2>
<p class="lede" data-zh="定制是我们的日常。从草图到现场，只需四步。">Custom is how we work. Four steps from first sketch to your site.</p>
<div class="steps"><div class="step on"><i></i><h3 data-zh="分享您的想法">Share your idea</h3><p data-zh="发送图片、图纸，或只告诉我们尺寸，其余交给我们。">Send a photo, drawing or just a size. We take it from there.</p></div>
<div class="step"><i></i><h3 data-zh="设计与报价">Design and quote</h3><p data-zh="我们出设计图，确认材质与尺寸，并发送报价。">We draw it up, confirm material and size, and send your quote.</p></div>
<div class="step"><i></i><h3 data-zh="曲阳制作">Made in Quyang</h3><p data-zh="在雕塑产业园内自有场地雕刻或加工制作。">Carved or fabricated at our own site in the sculpture park.</p></div>
<div class="step"><i></i><h3 data-zh="发货与安装">Shipped and installed</h3><p data-zh="出口包装，发往全球，并提供安装支持。">Packed for export and sent worldwide, with installation support.</p></div></div></div></div></section>
<section class="sec stone" id="projects" aria-label="Projects"><div class="wrap">
<div class="head"><h2 class="dust" data-split data-zh="我们的作品。">Work we’ve made.</h2><p class="lede rv" data-zh="来自我们自己工坊的部分作品。">A few pieces from our own workshop.</p></div>
<div class="proj rv">
<figure class="pj on" tabindex="0">{img("home-project-xishui", "index.html", "Project accordion 01", "ratio-45", "Horse sculptures, Xishui County, Hubei", "湖北浠水县的马群雕塑")}<span class="no">01</span><span class="vt" data-zh="湖北浠水县">Xishui County, Hubei</span><figcaption data-zh="湖北浠水县">Xishui County, Hubei</figcaption></figure>
<figure class="pj" tabindex="0">{img("home-project-nantong", "index.html", "Project accordion 02", "ratio-45", "Sculpture at a highway interchange, Nantong", "江苏南通高速路口的雕塑")}<span class="no">02</span><span class="vt" data-zh="江苏南通高速路口">Highway interchange, Nantong, Jiangsu</span><figcaption data-zh="江苏南通高速路口">Highway interchange, Nantong, Jiangsu</figcaption></figure>
<figure class="pj" tabindex="0">{img("home-project-sanya", "index.html", "Project accordion 03", "ratio-45", "Ring sculpture, Sanya", "三亚的环形雕塑")}<span class="no">03</span><span class="vt" data-zh="三亚市">Sanya</span><figcaption data-zh="三亚市">Sanya</figcaption></figure>
<figure class="pj" tabindex="0">{img("home-project-pylon", "index.html", "Project accordion 04", "ratio-45", "Landmark pylon", "精神堡垒")}<span class="no">04</span><span class="vt" data-zh="精神堡垒">Landmark sign (精神堡垒)</span><figcaption data-zh="精神堡垒">Landmark sign (精神堡垒)</figcaption></figure>
<figure class="pj" tabindex="0">{img("home-project-jiande", "index.html", "Project accordion 05", "ratio-45", "Horse group, Jiande, Hangzhou", "杭州建德的马群雕塑")}<span class="no">05</span><span class="vt" data-zh="杭州建德市">Jiande, Hangzhou</span><figcaption data-zh="杭州建德市">Jiande, Hangzhou</figcaption></figure>
<figure class="pj" tabindex="0">{img("home-project-suzhou", "index.html", "Project accordion 06", "ratio-45", "Openwork sculpture, Suzhou", "苏州的镂空雕塑")}<span class="no">06</span><span class="vt" data-zh="苏州市">Suzhou</span><figcaption data-zh="苏州市">Suzhou</figcaption></figure>
</div></div></section>
<section class="about ink-stone" id="about"><div class="pic2">{img("project-ningdu-03", "index.html", "About photograph", "ratio-45", "Stone figure being carved on site", "现场正在雕刻的人物雕塑", 'data-par="-0.06"')}</div>
<div class="txt"><span class="seal lg" aria-hidden="true"><b>嘉</b><b>阳</b></span><h2 class="dust" data-split data-zh="诞生于雕刻之乡。">Made in the hometown of carving.</h2>
<div class="chisel" role="presentation"></div>
<p data-zh="曲阳县嘉阳园林雕塑有限公司，2019 年成立于河北省保定市曲阳县，集设计、生产、销售、安装于一体，业务涵盖园林景观雕塑、景观小品、精神堡垒与地标标识、文化雕塑、文旅标识及异形定制加工。">Founded in 2019 in Quyang County, Baoding, Hebei, a place known as the hometown of carving, we are a sculpture company that designs, produces, sells and installs. We cover landscape sculpture projects, stainless steel sculpture, fiberglass sculpture, landscape features, landmark signs, cultural sculpture, cultural-tourism signage and custom shaped fabrication.</p>
<p class="addr" data-zh="{ah(C.ADDR_ZH)}">{C.ADDR_EN}</p></div></section>
<section class="cta sheen" aria-label="Get a quote"><div class="wrap">
<h2 class="dust" data-split data-zh="获取免费报价。">Get a free quote.</h2>
<p class="lede" data-zh="告诉我们您的想法，一张图片和大致尺寸即可开始。">Tell us what you have in mind. Photos and rough sizes are enough to start.</p>
<div class="btns"><a class="btn ink" href="quote.html" data-zh="获取报价">Get a quote</a><a class="btn line" href="mailto:{C.EMAIL}" data-zh="发送邮件">Email us</a></div>
<div class="contacts"><div><span data-zh="邮箱">Email</span>{C.EMAIL}</div><div><span data-zh="电话">Phone</span>{C.PHONE_DISPLAY}</div></div></div></section>'''
    page("index.html",
         "Jiayang Sculpture | Tradition carved. Future forged.",
         "嘉阳园林雕塑 | 传统，亲手雕琢。未来，精工锻造。",
         "Stone sculpture manufacturer in Quyang, China. Factory-direct garden statues, stainless steel and fiberglass sculpture, monuments and landscape signage. Made to your size and shipped worldwide.",
         "曲阳石雕与景观雕塑厂家。工厂直供园林雕塑、不锈钢与玻璃钢雕塑、纪念碑及景观标识，按尺寸定制，可发往海外。",
         body, priority="1.0", home=True)

STONE_CATS = {"garden", "monuments", "architectural", "religious"}
CHIPS = [
    ("garden", "Garden & Landscape", "园林景观雕塑", "stone"),
    ("monuments", "Monuments", "纪念碑", "stone"),
    ("architectural", "Architectural Stone", "建筑装饰石材", "stone"),
    ("religious", "Religious & Figure Statues", "宗教与人物雕像", "stone"),
    ("steel", "Stainless Steel & Fiberglass", "不锈钢与玻璃钢", "steel"),
    ("signage", "Landscape Features & Signage", "景观小品与标识", "steel"),
]
CHIP = {k: (e, z, f) for k, e, z, f in CHIPS}
SHOW_ORDER = [
    "steel-teardrop", "monument-standin", "phoenix", "frp-blue",
    "figure-chamdo", "steel-ring", "pegasus", "signage-pylon",
    "ningdu-water", "steel-ribbon", "horses-xishui", "steel-anchor",
    "garden-baotou", "frp-burger", "frp-pair", "signage-suzhou",
    "signage-xiyu", "frp-koi", "signage-nantong", "frp-teal",
    "frp-noodles", "frp-deer", "frp-sheep", "frp-cow",
    "frp-goldfish", "signage-huimin",
]
PRODUCT_STEPS = [
    ("Quote", "报价", "Send a photo, drawing or size. We reply with a quote.", "发送图片、图纸或尺寸，我们回复报价。"),
    ("Drawing and clay model approval", "图纸与泥塑小样确认", "We draw it up, and make a clay model where it helps, for you to approve before carving.", "我们出设计图，并在需要时制作泥塑小样，经您确认后再开始雕刻。"),
    ("Carving", "雕刻", "Made at our own site in the Quyang sculpture park.", "在曲阳雕塑产业园内自有场地制作。"),
    ("Crating and shipping", "装箱与发货", "Packed for export and sent worldwide, with installation support.", "出口包装，发往全球，并提供安装支持。"),
]
QUOTE_STEPS = [
    ("Quote", "报价", "Send a photo, drawing or size. We reply with a quote.", "发送图片、图纸或尺寸，我们回复报价。"),
    ("Drawing and clay model approval", "图纸与泥塑小样确认", "We draw it up, and make a clay model where it helps, for you to approve.", "我们出设计图，必要时制作泥塑小样，经您确认。"),
    ("Carving", "雕刻", "Made at our own site in the Quyang sculpture park.", "在曲阳雕塑产业园内自有场地制作。"),
    ("Crating and shipping", "装箱与发货", "Packed for export and sent worldwide, with installation support.", "出口包装，发往全球，并提供安装支持。"),
]
FACTORY_EN = "We design, produce, sell and install stone, stainless steel and fiberglass sculpture from Quyang County, Baoding, Hebei. Tell us the size and setting and we will quote a piece like this."
FACTORY_ZH = "我们在河北省保定市曲阳县设计、生产、销售并安装石材、不锈钢与玻璃钢雕塑。告诉我们尺寸与摆放环境，即可为您报价同类作品。"

def family_of(cat):
    return "stone" if cat in STONE_CATS else "steel"

def ordered_products():
    rank = {s: i for i, s in enumerate(SHOW_ORDER)}
    return sorted(C.PRODUCTS, key=lambda p: rank.get(p["slug"], 100))

def project_of(p):
    if not p.get("project"):
        return None
    return next(x for x in C.PROJECTS if x["slug"] == p["project"])

def mat_pair(p, card=False):
    unknown = p["material_en"] in ("To be confirmed", "On request")
    if unknown:
        if card:
            return "Material on request", "材质详询", True
        return "On request", "详询", True
    return p["material_en"], p["material_zh"], False

def sub_pair(p):
    if p.get("sub_en"):
        return p["sub_en"], p["sub_zh"]
    pr = project_of(p)
    if pr:
        return pr["en"], pr["zh"]
    if "Fiberglass" in p["material_en"]:
        return "Fiberglass sculpture", "玻璃钢雕塑"
    return p["material_en"], p["material_zh"]

def where_pair(p):
    pr = project_of(p)
    if pr:
        return pr["en"], pr["zh"]
    return "Current catalogue", "现有产品目录"

def frame_img(key, page, where, eager=False, cap_en=None, cap_zh=None, par=False, decorative=False, alt_en=None, alt_zh=None):
    use(key, page, where, "ratio-34")
    m = META[key]
    loading = "eager" if eager else "lazy"
    pri = ' fetchpriority="high"' if eager else ""
    if decorative:
        alt = ' alt=""'
    else:
        ae = m["alt_en"] if alt_en is None else alt_en
        az = m["alt_zh"] if alt_zh is None else alt_zh
        alt = f' alt="{H.escape(ae)}" data-zh-alt="{H.escape(az)}"'
    caps = f' data-cap-en="{H.escape(cap_en)}" data-cap-zh="{H.escape(cap_zh)}"' if cap_en else ""
    par_a = ' data-par="-0.04"' if par else ""
    style = ""
    if m["pos"] not in ("center center", "50% 50%", "center"):
        style = f' style="object-position:{H.escape(m["pos"])}"'
    return (
        f'<picture><source srcset="images/{key}.webp" type="image/webp">'
        f'<img src="images/{key}.jpg"{alt}{caps} width="{m["w"]}" height="{m["h"]}" '
        f'loading="{loading}" decoding="async"{pri}{par_a}{style}></picture>'
    )

def v2_card(p, page_name):
    fam = family_of(p["cat"])
    me, mz, _ask = mat_pair(p, card=True)
    se, sz = sub_pair(p)
    mark = (
        '<span class="mat seal-mini" aria-hidden="true">石</span>'
        if fam == "stone"
        else '<span class="mat plate sq" aria-hidden="true">钢</span>'
    )
    img = frame_img(p["images"][0], page_name, p["en"] + " card", par=True)
    return (
        f'<article class="pc {fam} rv" data-cat="{p["cat"]}"><div class="ph">{img}{mark}</div>'
        f'<h3 data-zh="{H.escape(p["zh"])}">{H.escape(p["en"])}</h3>'
        f'<p class="sub" data-zh="{H.escape(sz)}">{H.escape(se)}</p>'
        f'<div class="meta"><span class="mt" data-zh="{H.escape(mz)}">{H.escape(me)}</span>'
        f'<a class="more stretch" href="product-{p["slug"]}.html" data-zh="查看">View</a></div></article>'
    )

def flow_html(steps):
    parts = []
    for i, (e, z, de, dz) in enumerate(steps):
        parts.append(
            f'<div class="st rv" style="--d:{i * 0.12:.2f}s"><i></i>'
            f'<span class="tag" data-zh="第 {i + 1} 步">Step {i + 1}</span>'
            f'<h3 data-zh="{H.escape(z)}">{H.escape(e)}</h3>'
            f'<p data-zh="{H.escape(dz)}">{H.escape(de)}</p></div>'
        )
    return "".join(parts)

def products_page():
    items = ordered_products()
    counts = {k: sum(1 for p in C.PRODUCTS if p["cat"] == k) for k, *_ in CHIPS}
    chips = f'<button class="chip" type="button" data-cat="all" aria-pressed="true"><span data-zh="全部">All</span> <em>{len(items)}</em></button>'
    for k, e, z, f in CHIPS:
        mark = "<i></i>" if f == "stone" else '<i class="st"></i>'
        chips += (
            f'<button class="chip" type="button" data-cat="{k}" aria-pressed="false">{mark}'
            f'<span data-zh="{H.escape(z)}">{H.escape(e)}</span> <em>{counts[k]}</em></button>'
        )
    cards = "\n".join(v2_card(p, "products.html") for p in items)
    made = (
        '<div class="made rv" id="made" data-cat="architectural"><span class="seal" aria-hidden="true"><b>嘉</b><b>阳</b></span>'
        '<h3 data-zh="建筑装饰石材，按需定制。">Architectural stone, made to order.</h3>'
        '<p data-zh="罗马柱、壁炉与雕刻细节，按您的图纸与尺寸制作。官网暂无该类别的实拍照片，发一张参考图给我们即可开始。">'
        'Columns, fireplaces and carved detail, made to your drawing and size. We have no photos of this category online yet. Send us a reference to start.</p>'
        '<a class="btn ink" href="quote.html?category=architectural" data-zh="获取报价">Get a quote</a></div>'
    )
    made_fig = (
        '<div class="made rv" id="made-fig" data-cat="religious" hidden><span class="seal" aria-hidden="true"><b>嘉</b><b>阳</b></span>'
        '<h3 data-zh="宗教与人物雕像，按需定制。">Religious and figure statues, made to order.</h3>'
        '<p data-zh="人物与宗教题材可按参考图报价。此分类尚未确认，也没有目录照片。发一张参考图即可开始。">'
        'Figure and devotional sculpture can be quoted from your reference. This range is not confirmed yet, and there is no catalogue photograph. Send a reference to start.</p>'
        '<a class="btn ink" href="quote.html?category=religious" data-zh="获取报价">Get a quote</a></div>'
    )
    cut = frame_img("hero-stainless-teardrop", "products.html", "Products header, stainless steel", eager=True, decorative=True)
    body = f'''<section class="phead" aria-label="Products">
<span class="gh" aria-hidden="true">石</span>
<div class="cut sheen">{cut}<span class="gh2" aria-hidden="true">钢</span><div class="stat"><b>{len(items)}</b><span data-zh="件实拍作品">pieces from our own site</span></div></div>
<div class="in"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html" data-zh="首页">Home</a><span aria-hidden="true">/</span><span data-zh="产品">Products</span></nav>
<h1 class="dust" data-split data-zh="产品。">Products.</h1>
<p class="lede rv" data-zh="每件作品均为定制。石与钢，选一个起点。">Every piece is made to order. Stone or steel, pick a starting point.</p></div></section>
<div class="fbar"><div class="in" role="group" aria-label="Filter by category">{chips}<span class="sr" id="shown" aria-live="polite">{len(items)}</span></div></div>
<section class="psec"><div class="wrap"><div class="pgrid" id="pgrid">
{cards}
{made}
{made_fig}
</div></div></section>
<section class="cta sheen cta-strip"><div class="wrap"><h2 class="dust" data-split data-zh="没找到想要的？">Not seeing yours?</h2>
<p class="lede" data-zh="每件作品都按您的图片与尺寸定制。一张图片和大致尺寸即可开始。">Every piece is made to your photo and size. A picture and a rough size are enough to start.</p>
<div class="btns"><a class="btn ink" href="quote.html" data-zh="获取免费报价">Get a free quote</a></div></div></section>'''
    page("products.html",
         "Products | Wholesale Garden Statues and Custom Sculpture",
         "产品 | 园林雕塑批发与定制雕塑",
         "Wholesale garden statues and custom sculpture from a stone sculpture manufacturer in Quyang, China. Fiberglass, stainless steel and stone. Size customizable. No prices online.",
         "曲阳石雕厂家的园林雕塑批发与定制雕塑。玻璃钢、不锈钢与石材，尺寸可定制。网上不标价格。",
         body, og="hero-stainless-teardrop.jpg", priority="0.9")

def category_pages():
    for c in C.CATEGORIES:
        target = f"products.html?cat={c['id']}"
        canon = C.SITE_URL.rstrip("/") + "/" + target
        script = (
            "<script>(function(){var p=new URLSearchParams(location.search);"
            f'p.set("cat","{c["id"]}");location.replace("products.html?"+p.toString());}})();</script>'
        )
        en, zh, _fam = CHIP[c["id"]]
        body = f'''<section class="phead slim"><div class="in">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html" data-zh="首页">Home</a><span aria-hidden="true">/</span><a href="products.html" data-zh="产品">Products</a><span aria-hidden="true">/</span><span data-zh="{H.escape(zh)}">{H.escape(en)}</span></nav>
<h1 class="dust" data-split data-zh="{H.escape(zh)}">{H.escape(en)}</h1>
<p class="lede"><a href="{target}" data-zh="打开这一类产品。">Open this category.</a></p>
</div></section>
{script}'''
        page(
            f"category-{c['id']}.html", c["title_en"], c["title_zh"], c["desc_en"], c["desc_zh"], body,
            og=(c["image"] + ".jpg") if c["image"] else "hero-stainless-teardrop.jpg",
            priority="0.3", canonical=canon,
            extra_head=f'<meta http-equiv="refresh" content="0;url={target}">',
        )

def product_pages():
    for p in ordered_products():
        filename = f"product-{p['slug']}.html"
        cat_en, cat_zh, _fam = CHIP[p["cat"]]
        fam = family_of(p["cat"])
        me, mz, mask = mat_pair(p, card=False)
        we, wz = where_pair(p)
        kind_en = f"{cat_en} · {'On request' if mask else me}"
        kind_zh = f"{cat_zh} · {'详询' if mask else mz}"
        n = len(p["images"])
        thumbs, slides = [], []
        for i, key in enumerate(p["images"]):
            if p.get("project"):
                pr = project_of(p)
                ce, cz = f"{pr['en']} · {i + 1}/{n}", f"{pr['zh']} · {i + 1}/{n}"
            else:
                ce, cz = p["en"], p["zh"]
            cur = ' aria-current="true"' if i == 0 else ""
            thumbs.append(
                f'<button class="thumb" type="button" data-i="{i}" aria-label="Photo {i + 1}"{cur}>'
                f'{frame_img(key, filename, f"Thumbnail {i + 1}")}</button>'
            )
            slides.append(
                f'<div class="sl2{" on" if i == 0 else ""}">{frame_img(key, filename, f"Gallery {i + 1}", eager=(i == 0), cap_en=ce, cap_zh=cz)}</div>'
            )
        mark = (
            '<span class="mat seal-mini" aria-hidden="true">石</span>'
            if fam == "stone"
            else '<span class="mat plate sq" aria-hidden="true">钢</span>'
        )
        cap0e = slides and "" 
        if p.get("project"):
            pr = project_of(p)
            cap0e, cap0z = f"{pr['en']} · 1/{n}", f"{pr['zh']} · 1/{n}"
            loc_en, loc_zh, loc_ask = pr["en"], pr["zh"], False
        else:
            cap0e, cap0z = p["en"], p["zh"]
            loc_en, loc_zh, loc_ask = "On request", "详询", True
        rows = [
            ("Category", "类别", cat_en, cat_zh, False),
            ("Material", "材质", me, mz, mask),
        ]
        if fam == "stone":
            rows.append(("Stone type", "石材种类", "On request", "详询", True))
        rows.extend([
            ("Location", "项目地点", loc_en, loc_zh, loc_ask),
            ("Size", "尺寸", "On request", "详询", True),
            ("Finish", "表面处理", "On request", "详询", True),
            ("Lead time", "制作周期", "On request", "详询", True),
            ("Minimum order", "起订量", "On request", "详询", True),
            ("Price", "价格", "Quote on request", "详询报价", True),
        ])
        spec = "".join(
            f'<div><dt data-zh="{H.escape(kz)}">{H.escape(k)}</dt>'
            f'<dd{" class=\"ask\"" if ask else ""} data-zh="{H.escape(vz)}">{H.escape(v)}</dd></div>'
            for k, kz, v, vz, ask in rows
        )
        same = [x for x in ordered_products() if x["slug"] != p["slug"] and x["cat"] == p["cat"]]
        rest = [x for x in ordered_products() if x["slug"] != p["slug"] and x["cat"] != p["cat"]]
        rel = "\n".join(v2_card(x, filename) for x in (same + rest)[:4])
        ask = qlink(p["cat"], p["en"], p["zh"])
        body = f'''<section class="pdet stone"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html" data-zh="首页">Home</a><span aria-hidden="true">/</span><a href="products.html" data-zh="产品">Products</a><span aria-hidden="true">/</span><a href="products.html?cat={p["cat"]}" data-zh="{H.escape(cat_zh)}">{H.escape(cat_en)}</a><span aria-hidden="true">/</span><span data-zh="{H.escape(p["zh"])}">{H.escape(p["en"])}</span></nav>
<div class="cols">
<div class="gal"><div class="thumbs" role="group" aria-label="Photos">{"".join(thumbs)}</div>
<div class="mainph" id="mainph">{"".join(slides)}<span class="cnt"><b id="gi">1</b> / {n} · <span id="gcap" data-zh="{H.escape(cap0z)}">{H.escape(cap0e)}</span></span>{mark}</div></div>
<div class="pinfo"><div class="kind"><span class="seal" aria-hidden="true" style="width:22px;height:28px;font-size:11px"><b>嘉</b><b>阳</b></span><span data-zh="{H.escape(kind_zh)}">{H.escape(kind_en)}</span></div>
<h1 class="dust" data-split data-zh="{H.escape(p["h1_zh"])}">{H.escape(p["h1_en"])}</h1>
<p class="where" data-zh="{H.escape(wz)}">{H.escape(we)}</p>
<p class="lede" data-zh="{H.escape(p["lede_zh"])}">{H.escape(p["lede_en"])}</p>
<dl class="spec">{spec}</dl>
<div class="btns"><a class="btn ink" href="{ask}" data-zh="询价此作品">Ask about this piece</a><a class="btn line" href="mailto:{C.EMAIL}" data-zh="发送邮件">Email us</a></div>
<p class="fine" data-zh="每件作品均为定制，尺寸、材质与价格以报价为准。">Every piece is made to order. Size, material and price are confirmed in your quote.</p></div>
</div></div></section>
<section class="about-piece stone"><div class="wrap"><div class="cols"><h2 class="dust" data-split data-zh="关于这件作品">About this piece</h2>
<div class="rv"><p data-zh="{H.escape(p["lede_zh"])}">{H.escape(p["lede_en"])}</p>
<p data-zh="{H.escape(FACTORY_ZH)}">{H.escape(FACTORY_EN)}</p></div></div></div>
<div class="about-spacer"></div></section>
<section class="pstrip steel-dark"><div class="wrap"><div class="head"><h2 class="dust" data-split data-zh="曲阳制作。">Made in Quyang.</h2><p class="lede rv" data-zh="从报价到发货，四步完成。">From quote to shipment, in four steps.</p></div>
<div class="pflow">{flow_html(PRODUCT_STEPS)}</div>
<p class="sub-note" data-zh="草稿文案：流程请与工厂确认">Draft wording: confirm the process with the factory.</p></div></section>
<section class="related stone-deep"><div class="wrap"><div class="head"><h2 class="dust" data-split data-zh="相关作品">Related pieces</h2><a class="more" href="products.html" data-zh="查看全部产品">See all products</a></div>
<div class="pgrid">{rel}</div></div></section>
<section class="cta sheen"><div class="wrap"><h2 class="dust" data-split data-zh="想要一件类似的？">Want one like this?</h2><p class="lede" data-zh="告诉我们您的想法，一张图片和大致尺寸即可开始。">Tell us what you have in mind. Photos and rough sizes are enough to start.</p>
<div class="btns"><a class="btn ink" href="quote.html" data-zh="获取报价">Get a quote</a><a class="btn line" href="products.html" data-zh="浏览产品">Browse products</a></div></div></section>
<div class="mbar"><a class="btn ink" href="{ask}" data-zh="询价此作品">Ask about this piece</a><a class="btn line" href="mailto:{C.EMAIL}" data-zh="发送邮件">Email us</a></div>'''
        page(filename,
             f"{p['en']} | Jiayang Sculpture",
             f"{p['zh']} | 嘉阳园林雕塑",
             p["lede_en"], p["lede_zh"], body, og=META[p["images"][0]]["file"], priority="0.7")

def custom_page():
    steps = [
        ("Send requirements or reference images", "发送需求或参考图", "A photograph, a sketch, a rough size and the place it will stand.", "一张照片、一张草图、大致尺寸，以及安装地点。"),
        ("CAD / 3D renderings", "CAD 与三维效果图", "We draw the piece so you can check proportion and form.", "我们出图，方便您核对比例与造型。"),
        ("Confirm", "确认", "Material, size and the quote are agreed before making starts.", "制作开始前，确认材质、尺寸与报价。"),
        ("Carving", "雕刻与制作", "Stone is carved, or stainless steel and fiberglass are fabricated, in Quyang.", "在曲阳雕刻石材，或加工不锈钢与玻璃钢。"),
        ("Factory dry-fit and numbering", "厂内预拼并为每件编号", "Every piece is dry-fitted at the factory and numbered.", "每一构件在厂内预拼，并编号。"),
        ("Photo and video confirmation", "照片与视频确认", "You see the finished piece, or the numbered parts, before it leaves.", "发运前，您会看到成品或已编号构件的照片与视频。"),
        ("Packing and shipping", "包装与发运", "Wooden crates or steel frames, then shipping. See the shipping page for how it travels.", "木箱或钢架包装后发运。运输方式见运输页。"),
    ]
    st = "".join(f'<div class="step"><span class="n">{i}</span>{T("h3", a, b)}{T("p", c, d)}</div>' for i, (a, b, c, d) in enumerate(steps, 1))
    body = f'''<section class="pagehead"><div class="wrap">{T("h1", "Custom orders.", "定制。")}
{T("p", "Send a reference. We draw it, you confirm it, then it is made, numbered and packed.", "发来参考。我们出图，您确认，然后制作、编号、包装。", "lede")}</div></section>
<div class="steps seven wrap">{st}</div>
<section class="band"><div class="wrap prose">
{T("p", "Lead time is quoted with the drawing. A standard number of days is not published.", "工期随图纸报价。目前没有对外公布的标准天数。", "tbc")}
<p class="note-line">TODO: publish a real lead-time range when the factory confirms one.</p>
<div class="btns"><a class="btn pri" href="quote.html" data-zh="把需求发给我们">Send your brief</a></div>
</div></section>'''
    page("custom.html",
         "Custom Sculpture Orders | Jiayang Sculpture",
         "雕塑定制流程 | 嘉阳园林雕塑",
         "Custom sculpture from Quyang: send a reference, review CAD and 3D renderings, confirm, then carving, a factory dry-fit with every piece numbered, photo and video confirmation, packing and shipping.",
         "曲阳雕塑定制：发送参考，查看 CAD 与三维效果，确认后雕刻制作，厂内预拼并为每件编号，照片与视频确认，然后包装发运。",
         body, priority="0.8")

def projects_page():
    cards = []
    for pr in C.PROJECTS:
        key = f"project-{pr['slug']}-01"
        cards.append(f'''<a href="project-{pr["slug"]}.html">{fig(key, "projects.html", pr["en"] + " cover", "dark", "ratio-45")}
<div class="cap">{T("h3", pr["en"], pr["zh"])}{T("p", "Place label from the current site", "现有网站上的地点标题")}</div></a>''')
    body = f'''<section class="pagehead"><div class="wrap">{T("h1", "Projects.", "案例。")}
{T("p", "These are the cases on the current Jiayang site. Titles are the place names published there. A separate project name is not listed.", "这些是现有嘉阳网站上的案例。标题是网站上的地点名称。没有另列项目名称。", "lede")}
<p class="note-line">TODO: confirm formal project names with the owner. Two cases are both titled 杭州建德市 on the source site; they are shown here as separate pieces of work.</p>
</div></section>
<div class="pg">{"".join(cards)}</div>'''
    page("projects.html",
         "Projects | Sculpture Cases from Quyang",
         "案例 | 曲阳雕塑工程",
         "Installed sculpture cases from Quyang Jiayang: landscape work, landmark pylons and stainless-steel pieces, titled by the place names on the current site.",
         "曲阳嘉阳的已安装雕塑案例：景观作品、精神堡垒与不锈钢作品。标题沿用现有网站上的地点名称。",
         body, priority="0.8")

def project_pages():
    for pr in C.PROJECTS:
        keys = [f"project-{pr['slug']}-{i:02d}" for i in range(1, len(C.PROJECT_FILES[pr["slug"]]) + 1)]
        gal = "".join(f'<div>{fig(k, f"project-{pr["slug"]}.html", f"Gallery {n}", "dark", "ratio-45")}</div>' for n, k in enumerate(keys, 1))
        note = ""
        if pr["slug"].startswith("jiande"):
            note = T("p", "The current site uses the same place name, 杭州建德市, for two different cases. This page is one of them.", "现有网站用同一个地点名「杭州建德市」对应两组不同的案例。本页是其中一组。", "note-line")
        body = f'''<div class="wrap"><nav class="crumb"><a href="projects.html" data-zh="案例">Projects</a> / <span data-zh="{ah(pr["zh"])}">{pr["en"]}</span></nav>
<section class="pagehead" style="padding-top:12px;text-align:left">{T("h1", pr["en"], pr["zh"])}
{T("p", f"Published on the current site as {pr['label_zh']}. A formal project name is not listed. Material is not stated on that page.", f"现有网站标题为「{pr['label_zh']}」。没有另列正式项目名称。页面也未标注材质。", "lede")}
{note}
<div class="btns" style="justify-content:flex-start"><a class="btn pri" href="{qlink('signage' if pr['slug'] in ('pylon','xiyu','huimin') else 'steel', pr['en'], pr['zh'])}" data-zh="按此案例询价">Enquire about a piece like this</a></div>
</section></div>
<div class="pg">{gal}</div>'''
        body = body.replace(' style="padding-top:12px;text-align:left"', "").replace(' style="justify-content:flex-start"', "")
        page(f"project-{pr['slug']}.html",
             f"{pr['en']} | Jiayang Projects",
             f"{pr['zh']} | 嘉阳案例",
             f"Sculpture case published as {pr['label_zh']} on the current Jiayang site.",
             f"现有嘉阳网站上的案例，标题为「{pr['label_zh']}」。",
             body, og=META[keys[0]]["file"], priority="0.6")

def wholesale():
    body = f'''<section class="pagehead"><div class="wrap">{T("h1", "Wholesale and trade.", "批发与贸易。")}
{T("p", "For wholesalers, importers, landscape companies and contractors. The first market for this site is Australia, including Sydney and Melbourne, then the United Kingdom and the United States.", "面向批发商、进口商、景观公司与承包商。本站的第一市场是澳大利亚（包括悉尼与墨尔本），其次是英国与美国。", "lede")}
</div></section>
<section class="band" style="padding-top:0"><div class="wrap">
<ul class="listy">
<li><b data-zh="OEM 与定制">OEM and custom</b><span data-zh="按您的图纸、参考图或只按尺寸生产。">Made from your drawing, your reference, or a size alone.</span></li>
<li><b data-zh="批量报价">Bulk quotes</b><span data-zh="按材质、尺寸、数量和目的港报价。不在网上标价。">Quoted by material, size, quantity and destination. No prices online.</span></li>
<li><b data-zh="园林雕塑批发">Wholesale garden statues</b><span data-zh="玻璃钢、不锈钢或石材的园林雕塑，可按数量询价。">Garden statues in fiberglass, stainless steel or stone, quoted by quantity.</span></li>
<li><b data-zh="目录">Catalogue</b><span data-zh="可下载的目录还没有准备好。">A downloadable catalogue is not ready.</span></li>
<li><b data-zh="工期">Lead time</b><span class="tbc" data-zh="待确认。图纸确认后在报价中给出。">To be confirmed. It is given in the quote, with the drawing.</span></li>
<li><b data-zh="起订量">Minimum order</b><span class="tbc" data-zh="待确认。按单件报价，没有公布的统一起订量。">To be confirmed. Each piece is quoted. A standard minimum is not published.</span></li>
</ul>
<p class="note-line">TODO: catalogue file, a real lead-time range, and a real minimum order quantity.</p>
<div class="btns"><a class="btn pri" href="quote.html?category=garden" data-zh="索取批量报价">Request a bulk quote</a>
<span class="btn sec" aria-disabled="true" data-zh="目录即将提供">Catalogue coming soon</span></div>
</div></section>'''
    body = body.replace(' style="padding-top:0"', "")
    page("wholesale.html",
         "Wholesale Garden Statues | Trade Buyers",
         "园林雕塑批发 | 贸易采购",
         "Wholesale garden statues and OEM sculpture for importers, landscape companies and contractors. Factory-direct from Quyang, China. Bulk quotes. Catalogue coming soon.",
         "面向进口商、景观公司与承包商的园林雕塑批发与 OEM。曲阳工厂直供，可询批量报价。目录即将提供。",
         body, priority="0.7")

def shipping():
    rows = [
        ("Packing", "包装", "Wooden crates or steel frames.", "木箱或钢架。"),
        ("Timber standard", "木材标准", "ISPM 15 compliant.", "符合 ISPM 15。"),
        ("Numbering", "编号", "Every piece is numbered and matches the installation drawing.", "每一构件都有编号，并与安装图对应。"),
        ("Drawings and video", "图纸与视频", "English installation drawings and a video are included.", "附英文安装图和视频。"),
        ("During installation", "安装过程", "Remote video guidance. Where we know a suitable local installer, we say so in the quote. We do not publish a directory of installers.", "可提供远程视频指导。若我们知道合适的当地安装方，会在报价中说明。我们不公布安装方名录。"),
        ("Australia", "澳大利亚", "A ChAFTA certificate of origin is available on request. Australian import duty may qualify for 0%. The rate depends on the goods and the importer’s paperwork.", "可应要求提供中澳自贸协定原产地证。澳大利亚进口关税有可能适用 0%。具体税率取决于货物与进口方的文件。"),
        ("Fountains", "喷泉", "A garden fountain ships as stone parts only. Buy the pump locally so it matches your voltage and can be serviced where you live.", "花园喷泉只发运石材构件。水泵建议在当地购买，以便匹配电压并便于维修。"),
        ("Lead time", "工期", "Quoted with the drawing. Not published as a fixed number.", "随图纸报价。没有固定公布的天数。"),
    ]
    lis = "".join(f'<li><b data-zh="{ah(z)}">{e}</b><span data-zh="{ah(vz)}">{v}</span></li>' for e, z, v, vz in rows)
    body = f'''<section class="pagehead"><div class="wrap">{T("h1", "Shipping and installation.", "运输与安装。")}
{T("p", "Crated, numbered, and documented in English. Australia is the first market this site is written for.", "装箱、编号，并附英文文件。本站首先为澳大利亚的买家而写。", "lede")}</div></section>
<section><div class="wrap"><ul class="listy">{lis}</ul>
<p class="note-line">TODO: a published lead-time range, and any installer names the factory is willing to recommend.</p></div></section>'''
    page("shipping.html",
         "Shipping and Installation | Jiayang Sculpture",
         "运输与安装 | 嘉阳园林雕塑",
         "Export packing in wooden crates or steel frames, ISPM 15, every piece numbered, English installation drawings and video, remote guidance. A ChAFTA certificate of origin is available; Australian duty may qualify for 0%.",
         "出口包装为木箱或钢架，符合 ISPM 15，每件编号，附英文安装图与视频，可远程指导。可提供中澳自贸协定原产地证，澳大利亚关税有可能适用 0%。",
         body, priority="0.7")

def about():
    body = f'''<section class="pagehead"><div class="wrap">{T("h1", "About us.", "关于我们。")}
{T("p", "Quyang Jiayang Garden Sculpture Co., Ltd. A stone sculpture manufacturer in China, in the hometown of carving.", "曲阳县嘉阳园林雕塑有限公司。位于雕刻之乡的中国石雕厂家。", "lede")}
<div class="about-logo"><span class="site-logo" role="img" aria-label="Jiayang Garden Sculpture"></span></div>
</div></section>
<section><div class="wrap prose">
{T("p", "The company was founded in 2019 in Quyang County, Baoding, Hebei, a place known as the hometown of carving. It designs, produces, sells and installs. Registered capital is RMB 5 million. The workshop is inside the Modern Sculpture Industrial Park.", "公司成立于 2019 年，位于有「雕刻之乡」之称的河北省保定市曲阳县。集设计、生产、销售、安装于一体。注册资本 500 万元人民币。厂区在现代雕塑产业园内。")}
{T("p", "The work covers garden and landscape sculpture, stainless steel sculpture, fiberglass sculpture, landscape features, landmark pylons (精神堡垒), cultural sculpture, cultural-tourism signage and irregular fabrication. The places it builds for include cities, scenic areas, commercial sites, parks and squares.", "业务涵盖园林景观雕塑、不锈钢雕塑、玻璃钢雕塑、景观小品、精神堡垒、文化雕塑、文旅标识及异形加工。涉及的场所包括城市、景区、商业空间、公园与广场。")}
{T("p", "The company’s own line is “quality first, ideas first.” Stone carving and irregular work in stainless steel and fiberglass are done in the same workshop.", "公司的经营理念是「质量为本，创意先行」。石材雕刻与不锈钢、玻璃钢异形加工在同一厂区完成。")}
<p class="addr" data-zh="{ah(C.ADDR_ZH)}">{C.ADDR_EN}</p>
<p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><br><a href="tel:{C.PHONE_TEL}">{C.PHONE_DISPLAY}</a></p>
</div></section>
<div class="pg">
{fig("about-workshop-frame", "about.html", "Workshop frame", "dark", "ratio-45")}
{fig("about-fitup-teardrop", "about.html", "Fit-up in the workshop", "dark", "ratio-45")}
{fig("about-workshop-people", "about.html", "Workshop floor", "dark", "ratio-45")}
</div>
<p class="note-line wrap">TODO: replace these watermarked workshop photographs with originals from the owner. The logo above is the mark from the current site; replace images/logo.png to change it.</p>'''
    # pg expects anchors; bare figures are ok if we don't rely on the anchor rule. Use a simple grid via pg which styles `a` not figures.
    body = body.replace('<div class="pg">', '<div class="grid">').replace("</div>\n<p class=\"note-line wrap\">", '</div>\n<p class="note-line wrap">')
    page("about.html",
         "About Jiayang | Stone Sculpture Manufacturer China",
         "关于嘉阳 | 曲阳石雕厂家",
         "Quyang Jiayang Garden Sculpture Co., Ltd., founded in 2019 in Quyang, the hometown of carving. Registered capital RMB 5 million. Design, production, sales and installation. Stone, stainless steel and fiberglass.",
         "曲阳县嘉阳园林雕塑有限公司，2019 年成立于雕刻之乡曲阳。注册资本 500 万元。设计、生产、销售、安装。材料为石材、不锈钢与玻璃钢。",
         body, priority="0.7")

def quote_steps_html():
    parts = []
    for n, (e, z, de, dz) in enumerate(QUOTE_STEPS, 1):
        parts.append(
            f'<li class="qn"><i aria-hidden="true">{n}</i><div>'
            f'<h3 data-zh="{H.escape(z)}">{H.escape(e)}</h3>'
            f'<p data-zh="{H.escape(dz)}">{H.escape(de)}</p></div></li>'
        )
    return "".join(parts)

def quote_page():
    qr = frame_img("wechat-qr", "quote.html", "WeChat QR", alt_en="WeChat QR code", alt_zh="微信二维码")
    qs = quote_steps_html()
    tel = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.5 9 3l1.6 4-1.7 1.4a11 11 0 0 0 5.7 5.7L16 12.4l4 1.6-.5 2.4a2.4 2.4 0 0 1-2.4 2A14.6 14.6 0 0 1 4.6 5.9a2.4 2.4 0 0 1 2-2.4Z"/></svg>'
    mail = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3z"/><path d="m3.5 6.8 8.5 6.4 8.5-6.4"/></svg>'
    wa = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.2-4.2A8 8 0 1 1 8.3 18.9Z"/><path d="M9.2 8.6c.3 3 2.7 5.4 5.8 6l1-1.4-2-1-.9.7a4 4 0 0 1-1.8-1.8l.7-.9-1-2Z"/></svg>'
    pin = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.3"/></svg>'
    seal = '<span class="seal" aria-hidden="true"><b>嘉</b><b>阳</b></span>'
    body = f'''<section class="phead slim"><span class="gh" aria-hidden="true" style="left:auto;right:6%">询</span>
<div class="in"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html" data-zh="首页">Home</a><span aria-hidden="true">/</span><span data-zh="获取报价">Get a quote</span></nav>
<h1 class="dust" data-split data-zh="获取免费报价。">Get a free quote.</h1>
<p class="lede rv" data-zh="最快的方式是直接联系我们。<br>一张图片和大致尺寸即可开始。">The quickest way is to reach us directly. A photo and a rough size are enough to start.</p></div></section>
<section class="qwrap"><div class="wrap">
<div class="qc-grid" id="contact">
<a class="cc c-tel steel-dark sheen rv" href="tel:{C.PHONE_TEL}"><span class="seal-pos">{seal}</span>
<span class="cc-k"><i class="ic">{tel}</i><span data-zh="电话">Call us</span></span>
<b class="cc-v num">18203128981</b>
<span class="cc-go"><span data-zh="立即拨打">Call now</span><em aria-hidden="true"></em></span></a>
<a class="cc c-mail steel-light sheen rv" href="mailto:{C.EMAIL}" style="--d:.08s">
<span class="cc-k"><i class="ic">{mail}</i><span data-zh="邮箱">Email</span></span>
<b class="cc-v mail">{C.EMAIL}</b>
<span class="cc-go"><span data-zh="发送邮件">Write to us</span><em aria-hidden="true"></em></span></a>
<!-- TODO: confirm +86 18203128981 is registered on WhatsApp. The card stays; the owner has not confirmed it. wa.me assumes +86 18203128981. -->
<a class="cc c-wa rv" href="https://wa.me/{C.WHATSAPP}" target="_blank" rel="noopener" style="--d:.12s">
<span class="cc-k"><i class="ic">{wa}</i><span>WhatsApp</span></span>
<b class="cc-v wa">+86 182 0312 8981</b>
<span class="cc-go"><span data-zh="在 WhatsApp 上聊">Chat on WhatsApp</span><em aria-hidden="true"></em></span></a>
<div class="cc c-wx rv" style="--d:.16s"><div class="qr">{qr}</div>
<div class="wxt"><span class="cc-k"><span data-zh="微信">WeChat</span></span><b class="cc-v wxv" data-zh="扫码添加微信">Scan to add us</b><p data-zh="二维码取自现有官网。">QR code from the current website.</p></div></div>
<div class="cc c-addr ink-stone rv" style="--d:.2s"><span class="cc-k"><i class="ic">{pin}</i><span data-zh="工厂地址">Factory</span></span>
<p class="addr" data-zh="{H.escape(C.ADDR_ZH)}">{H.escape(C.ADDR_EN)}</p>
<span class="web">www.jiayangdiaosu.com</span></div>
</div>
<div class="qm-cols">
<div class="qm rv" id="qmwrap"><div class="qm-in" id="qmin">
<h2 data-zh="留下一句话。">Or leave us a note.</h2>
<p class="qm-lede" data-zh="说说您想做什么，我们会回复。">Tell us what you would like made. We will get back to you.</p>
<!-- TODO: set data-endpoint to a Formspree URL (https://formspree.io/f/xxxxxxxx) or the word netlify. Until then Send opens an email to {C.EMAIL}. Mailto cannot attach the photos. -->
<form id="qm" name="quote" method="POST" action="" enctype="multipart/form-data" novalidate data-netlify="true" netlify-honeypot="bot-field" data-endpoint="TODO" data-mail="{C.EMAIL}">
<input type="hidden" name="form-name" value="quote">
<p hidden><label>Company <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<input type="hidden" name="category" id="qcat" value="">
<input type="hidden" name="item" id="qitem" value="">
<div class="ff"><input id="qn" name="name" type="text" placeholder=" " autocomplete="name" required><label for="qn" data-zh="您的姓名">Your name</label><span class="ul"></span><small class="em" data-zh="请填写姓名。">Please add your name.</small></div>
<div class="ff"><input id="qc" name="contact" type="text" placeholder=" " autocomplete="email" required><label for="qc" data-zh="邮箱或 WhatsApp">Email or WhatsApp</label><span class="ul"></span><small class="em" data-zh="请留下邮箱或 WhatsApp 号码。">Please add an email or WhatsApp number.</small></div>
<div class="ff ta"><textarea id="qmsg" name="message" rows="4" placeholder=" " required></textarea><label for="qmsg" data-zh="想做什么？">What would you like made?</label><span class="ul"></span><small class="em" data-zh="请写几句话。">Please write a few words.</small></div>
<div class="qup"><label class="recess" for="qfile"><span class="plus" aria-hidden="true">+</span><span class="rt"><b data-zh="添加参考照片">Add a reference photo</b><small data-zh="选填，最多 3 张">Optional, up to 3</small></span></label><input type="file" id="qfile" name="photos" accept="image/*" multiple class="sr"><ul class="thumbs2" id="qthumbs" aria-live="polite"></ul></div>
<button type="submit" class="qm-send"><span class="sg" aria-hidden="true">{seal}</span><span class="st" data-zh="发送留言">Send message</span></button>
<p class="qm-note" data-zh="将打开写给 {C.EMAIL} 的邮件。照片请在邮件中附上。">Opens an email to {C.EMAIL}. Add any photos in your mail app.</p>
</form></div>
<div class="qm-thanks" id="qthanks" hidden><div class="stampbox" id="stampbox"><span class="seal lg bigstamp" aria-hidden="true"><b>嘉</b><b>阳</b></span></div>
<h2 id="qthx" data-zh="谢谢，已收到。">Thank you. Got it.</h2>
<p id="qthx-p" data-zh="邮件程序应会打开这封留言。如果没有，请写信至 {C.EMAIL}。">Your email app should open with this note. If it does not, write to {C.EMAIL}.</p>
<div class="btns"><a class="btn ink" href="tel:{C.PHONE_TEL}" data-zh="拨打电话">Call us</a><button type="button" class="btn line" id="qagain" data-zh="再写一条">Write another</button></div></div></div>
<aside class="qnext steel-light sheen rv" style="--d:.1s"><h2 data-zh="接下来会怎样">What happens next</h2><ol class="qsteps">{qs}</ol><p class="draftnote" data-zh="草稿文案：流程请与工厂确认">Draft wording: confirm the process with the factory.</p></aside>
</div></div></section>'''
    page("quote.html",
         "Get a Quote | Jiayang Sculpture",
         "获取报价 | 嘉阳园林雕塑",
         "Call, email or send a short note for a quote on custom sculpture from Quyang, China. A photo and a rough size are enough to start.",
         "致电、发邮件或留一句话，向曲阳嘉阳询价。一张图片和大致尺寸即可开始。",
         body, priority="0.8")

def returns():
    body = f'''<section class="pagehead"><div class="wrap">{T("h1", "Returns and refunds.", "退换与退款。")}
{T("p", "This policy is not finished.", "本政策尚未写完。", "lede")}</div></section>
<section><div class="wrap prose">
{T("p", "TODO for the owner: write the returns and refund policy before the site is used for sales.", "待工厂主理人填写：在网站用于销售之前，写好退换与退款政策。")}
{T("p", "Purchases by consumers in Australia are covered by the Australian Consumer Law, including guarantees that goods are of acceptable quality and match their description. This page will be written to sit alongside those guarantees.", "澳大利亚消费者的购买受《澳大利亚消费者法》保护，包括货物应具备可接受的质量并与描述相符。本页将按这些保障来写。")}
{T("p", "Until the policy is published, write to us and we will look at the order with you.", "在政策公布之前，请来信，我们会和您一起看这张订单。")}
<p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>
</div></section>'''
    page("returns.html",
         "Returns and Refunds | Jiayang Sculpture",
         "退换与退款 | 嘉阳园林雕塑",
         "Returns and refunds policy for Jiayang Sculpture. The text is not final. Australian Consumer Law guarantees still apply to consumer purchases in Australia.",
         "嘉阳园林雕塑的退换与退款政策。正文尚未定稿。在澳大利亚的消费购买仍受《澳大利亚消费者法》保障。",
         body, priority="0.3")

def missing():
    page("404.html", "Page not found | Jiayang Sculpture", "未找到页面 | 嘉阳园林雕塑",
         "This page is not on the Jiayang Sculpture site.", "嘉阳园林雕塑网站上没有这一页。",
         f'<section class="pagehead"><div class="wrap">{T("h1", "That page is not here.", "没有这一页。")}<p><a class="btn pri" href="index.html" data-zh="回到首页">Back to the home page</a></p></div></section>',
         priority="0.1")

def manifests():
    USES.append(dict(file="logo.png", page="about.html and every page header (hidden until --logo-display is block)",
                      where="Logo slot, CSS variable --logo-image", w=META["logo-jiayang"]["w"], h=META["logo-jiayang"]["h"],
                      rec="1400x740", aspect="2/1", fit="contain", pos="left center",
                      note="Single logo file. Overwrite images/logo.png only. There is no webp sibling. Current theme hides it in the header and shows it on the about page."))
    for file, page, where, rec, aspect, fit, pos, note in C.PENDING_SLOTS:
        USES.append(dict(file=file, page=page, where=where, w="", h="", rec=rec, aspect=aspect, fit=fit, pos=pos, note=note))
    fields = ["file_name", "page", "position", "width_px", "height_px", "recommended_px", "aspect_ratio", "object_fit", "object_position", "notes"]
    with (ROOT / "images.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for u in USES:
            w.writerow({
                "file_name": u["file"], "page": u["page"], "position": u["where"],
                "width_px": u["w"], "height_px": u["h"], "recommended_px": u["rec"],
                "aspect_ratio": u["aspect"], "object_fit": u["fit"], "object_position": u["pos"],
                "notes": u["note"],
            })
    grouped = {}
    for u in USES:
        grouped.setdefault(u["file"], []).append(u)
    lines = ["# Image manifest", "",
             "Photographs are watermarked exports. Replace a file by overwriting it with the same name.",
             "Photographs are a pair: `name.jpg` is the master and `name.webp` is derived.",
             "After you replace a jpg, run `python3 scripts/webp.py` so the webp matches.",
             "Or overwrite both files yourself. Browsers that support WebP will keep showing the old webp until you do.",
             "",
             "The logo is the exception: one file, `images/logo.png`, referenced by `--logo-image` in `css/theme.css`. No webp. Overwriting that file is enough.",
             "",
             "Every photograph sits in a fixed-aspect frame with `object-fit` and `object-position`, so a replacement with a different ratio is cropped, not stretched.",
             "",
             "Slots marked PENDING have no file yet. Do not invent a picture for them.",
             ""]
    for name, rows in grouped.items():
        r0 = rows[0]
        lines.append(f"## `{name}`")
        lines.append("")
        lines.append(f"- Current size: {r0['w']}×{r0['h']}" if r0["w"] else "- Current size: none")
        lines.append(f"- Recommended replacement: {r0['rec'] or 'n/a'}")
        lines.append(f"- Fit / position: {r0['fit']} / {r0['pos']}")
        lines.append(f"- Note: {r0['note']}")
        lines.append("- Used at:")
        for r in rows:
            if r["where"].endswith("(webp)"):
                continue
            lines.append(f"  - {r['page']} — {r['where']} ({r['aspect']})")
        lines.append("")
    (ROOT / "IMAGES.md").write_text("\n".join(lines), encoding="utf-8")

def seo_files():
    urls = []
    for name, pri in PAGES:
        if name == "404.html":
            continue
        loc = C.SITE_URL.rstrip("/") + "/" + ("" if name == "index.html" else name)
        urls.append(f"  <url><loc>{loc}</loc><priority>{pri}</priority></url>")
    (ROOT / "sitemap.xml").write_text(
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + "\n".join(urls) + "\n</urlset>\n",
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nDisallow: /\n",
        encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")

def audit():
    forbidden = ["headstone", "tombstone", "cemetery", "墓碑", "墓石", "公墓", "陵园", "monumental", "mason", "memorials", "no refund", "no returns", "不退货", "不退款"]
    bad = []
    for p in list(ROOT.glob("*.html")) + list(ROOT.glob("*.xml")) + [ROOT / "robots.txt"]:
        text = p.read_text(encoding="utf-8").lower()
        for w in forbidden:
            if w in text:
                bad.append(f"{p.name}: {w}")
    # v2 component CSS uses the approved prototype's own color stops.
    # Forbidden-word scan above is the content check.
    if bad:
        print("AUDIT FAILED")
        print("\n".join(bad))
        sys.exit(1)
    print(f"pages {len(PAGES)} images {len(list(IMG.iterdir()))} uses {len(USES)} audit ok")

def main():
    prepare_images()
    home()
    products_page()
    category_pages()
    product_pages()
    custom_page()
    projects_page()
    project_pages()
    wholesale()
    shipping()
    about()
    quote_page()
    returns()
    missing()
    manifests()
    seo_files()
    audit()

if __name__ == "__main__":
    main()
