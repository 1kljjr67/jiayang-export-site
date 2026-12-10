# Image manifest

Photographs are watermarked exports. Replace a file by overwriting it with the same name.
Photographs are a pair: `name.jpg` is the master and `name.webp` is derived.
After you replace a jpg, run `python3 scripts/webp.py` so the webp matches.
Or overwrite both files yourself. Browsers that support WebP will keep showing the old webp until you do.

The logo is the exception: one file, `images/logo.png`, referenced by `--logo-image` in `css/theme.css`. No webp. Overwriting that file is enough.

Every photograph sits in a fixed-aspect frame with `object-fit` and `object-position`, so a replacement with a different ratio is cropped, not stretched.

Slots marked PENDING have no file yet. Do not invent a picture for them.

## `category-monuments-standin.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: TODO stand-in. The Chinese site has no monument photograph. Closest existing work (Ningdu figure). Replace this file.
- Used at:
  - index.html — Hero, left stone arch (3/2)
  - products.html — Monument photograph to follow card (4/3)
  - product-monument-standin.html — Thumbnail 1 (4/3)
  - product-monument-standin.html — Gallery 1 (4/3)
  - product-figure-chamdo.html — Monument photograph to follow card (4/3)
  - product-ningdu-water.html — Monument photograph to follow card (4/3)

## `category-monuments-standin.webp`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `hero-stainless-teardrop.jpg`

- Current size: 600×800
- Recommended replacement: 1800x2400
- Fit / position: cover / center center
- Note: Home hero, right panel. Same source photo as the Jiande teardrop case.
- Used at:
  - index.html — Hero, right stainless steel (3/2)
  - products.html — Products header, stainless steel (3/4)

## `hero-stainless-teardrop.webp`

- Current size: 600×800
- Recommended replacement: 1800x2400
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `category-garden-phoenix.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: Home and garden category image.
- Used at:
  - index.html — Garden and landscape card (4/3)

## `category-garden-phoenix.webp`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-ningdu-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery ningdu. Watermarked source 61029994.
- Used at:
  - index.html — Monuments card (closest existing work, stand-in) (4/5)
  - products.html — Statue by the water card (4/5)
  - product-monument-standin.html — Thumbnail 2 (4/5)
  - product-monument-standin.html — Gallery 2 (4/5)
  - product-monument-standin.html — Statue by the water card (4/5)
  - product-ningdu-water.html — Thumbnail 1 (4/5)
  - product-ningdu-water.html — Gallery 1 (4/5)
  - project-ningdu.html — Gallery 2 (4/5)

## `project-ningdu-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-baotou-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery baotou. Watermarked source 61030025.
- Used at:
  - index.html — Architectural stone card (4/5)
  - products.html — White stone with red discs card (4/5)
  - product-phoenix.html — White stone with red discs card (4/5)
  - product-pegasus.html — White stone with red discs card (4/5)
  - product-horses-xishui.html — White stone with red discs card (4/5)
  - product-garden-baotou.html — Thumbnail 1 (4/5)
  - product-garden-baotou.html — Gallery 1 (4/5)
  - projects.html — Qingshan District, Baotou cover (4/5)
  - project-baotou.html — Gallery 1 (4/5)

## `project-baotou-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029957.
- Used at:
  - index.html — Religious and figure card (4/5)
  - products.html — Tibetan Buddhist Eight Auspicious Symbols card (4/5)
  - product-figure-chamdo.html — Thumbnail 1 (4/5)
  - product-figure-chamdo.html — Gallery 1 (4/5)
  - projects.html — Chamdo, Tibet cover (4/5)
  - project-chamdo.html — Gallery 1 (4/5)

## `project-chamdo-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `category-steel-ribbon.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: Home and stainless-steel category image.
- Used at:
  - index.html — Stainless steel card (4/3)

## `category-steel-ribbon.webp`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `category-signage-pylon.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center 30%
- Note: Home and signage category image.
- Used at:
  - index.html — Signage card (4/3)

## `category-signage-pylon.webp`

- Current size: 600×800
- Recommended replacement: 1600x1200
- Fit / position: cover / center 30%
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `about-workshop-frame.jpg`

- Current size: 600×800
- Recommended replacement: 1600x2000
- Fit / position: cover / center center
- Note: About page, process photo.
- Used at:
  - index.html — Story 1, steel framework (4/5)
  - about.html — Workshop frame (4/5)

## `about-workshop-frame.webp`

- Current size: 600×800
- Recommended replacement: 1600x2000
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `about-fitup-teardrop.jpg`

- Current size: 600×800
- Recommended replacement: 1600x2000
- Fit / position: cover / center center
- Note: About page, process photo.
- Used at:
  - index.html — Story 2, fabrication (4/5)
  - about.html — Fit-up in the workshop (4/5)

## `about-fitup-teardrop.webp`

- Current size: 600×800
- Recommended replacement: 1600x2000
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `story-workshop.jpg`

- Current size: 600×800
- Recommended replacement: 2400x1600
- Fit / position: cover / center 42%
- Note: Home scroll-story background. Portrait original will be cropped by object-fit.
- Used at:
  - index.html — Story 3, shaping steel (3/2)

## `story-workshop.webp`

- Current size: 600×800
- Recommended replacement: 2400x1600
- Fit / position: cover / center 42%
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-xiyu-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery xiyu. Watermarked source 61030021.
- Used at:
  - index.html — Story 4, installed on site (4/5)
  - products.html — Village entrance sculpture, Xiyu card (4/5)
  - product-signage-pylon.html — Village entrance sculpture, Xiyu card (4/5)
  - product-signage-suzhou.html — Village entrance sculpture, Xiyu card (4/5)
  - product-signage-xiyu.html — Thumbnail 1 (4/5)
  - product-signage-xiyu.html — Gallery 1 (4/5)
  - product-signage-nantong.html — Village entrance sculpture, Xiyu card (4/5)
  - product-signage-huimin.html — Village entrance sculpture, Xiyu card (4/5)
  - projects.html — Xiyu Village, Beijing cover (4/5)
  - project-xiyu.html — Gallery 1 (4/5)

## `project-xiyu-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `home-project-xishui.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Home project strip. Independent copy of the Xishui cover.
- Used at:
  - index.html — Project accordion 01 (4/5)

## `home-project-xishui.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `home-project-nantong.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Home project strip.
- Used at:
  - index.html — Project accordion 02 (4/5)

## `home-project-nantong.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `home-project-sanya.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Home project strip.
- Used at:
  - index.html — Project accordion 03 (4/5)

## `home-project-sanya.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `home-project-pylon.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Home project strip.
- Used at:
  - index.html — Project accordion 04 (4/5)

## `home-project-pylon.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `home-project-jiande.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Home project strip.
- Used at:
  - index.html — Project accordion 05 (4/5)

## `home-project-jiande.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `home-project-suzhou.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Home project strip.
- Used at:
  - index.html — Project accordion 06 (4/5)

## `home-project-suzhou.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-ningdu-03.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery ningdu. Watermarked source 61029995.
- Used at:
  - index.html — About photograph (4/5)
  - project-ningdu.html — Gallery 3 (4/5)

## `project-ningdu-03.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-jiande-teardrop-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery jiande-teardrop. Watermarked source 61030012.
- Used at:
  - products.html — Mirrored sculpture, Jiande card (4/5)
  - product-steel-teardrop.html — Thumbnail 1 (4/5)
  - product-steel-teardrop.html — Gallery 1 (4/5)
  - product-monument-standin.html — Mirrored sculpture, Jiande card (4/5)
  - product-phoenix.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-blue.html — Mirrored sculpture, Jiande card (4/5)
  - product-figure-chamdo.html — Mirrored sculpture, Jiande card (4/5)
  - product-steel-ring.html — Mirrored sculpture, Jiande card (4/5)
  - product-pegasus.html — Mirrored sculpture, Jiande card (4/5)
  - product-ningdu-water.html — Mirrored sculpture, Jiande card (4/5)
  - product-steel-ribbon.html — Mirrored sculpture, Jiande card (4/5)
  - product-horses-xishui.html — Mirrored sculpture, Jiande card (4/5)
  - product-steel-anchor.html — Mirrored sculpture, Jiande card (4/5)
  - product-garden-baotou.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-burger.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-pair.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-koi.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-teal.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-noodles.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-deer.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-sheep.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-cow.html — Mirrored sculpture, Jiande card (4/5)
  - product-frp-goldfish.html — Mirrored sculpture, Jiande card (4/5)
  - projects.html — Jiande, Hangzhou — mirrored sculpture cover (4/5)
  - project-jiande-teardrop.html — Gallery 1 (4/5)

## `project-jiande-teardrop-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-phoenix.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Product page. Same source as the garden category image; separate file.
- Used at:
  - products.html — Fiberglass phoenix card (1/1)
  - product-monument-standin.html — Fiberglass phoenix card (1/1)
  - product-phoenix.html — Thumbnail 1 (1/1)
  - product-phoenix.html — Gallery 1 (1/1)
  - product-figure-chamdo.html — Fiberglass phoenix card (1/1)
  - product-pegasus.html — Fiberglass phoenix card (1/1)
  - product-ningdu-water.html — Fiberglass phoenix card (1/1)
  - product-horses-xishui.html — Fiberglass phoenix card (1/1)
  - product-garden-baotou.html — Fiberglass phoenix card (1/1)

## `product-phoenix.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-blue.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass figure, blue card (1/1)
  - product-steel-teardrop.html — Fiberglass figure, blue card (1/1)
  - product-monument-standin.html — Fiberglass figure, blue card (1/1)
  - product-frp-blue.html — Thumbnail 1 (1/1)
  - product-frp-blue.html — Gallery 1 (1/1)
  - product-figure-chamdo.html — Fiberglass figure, blue card (1/1)
  - product-steel-ring.html — Fiberglass figure, blue card (1/1)
  - product-ningdu-water.html — Fiberglass figure, blue card (1/1)
  - product-steel-ribbon.html — Fiberglass figure, blue card (1/1)
  - product-steel-anchor.html — Fiberglass figure, blue card (1/1)
  - product-frp-burger.html — Fiberglass figure, blue card (1/1)
  - product-frp-pair.html — Fiberglass figure, blue card (1/1)
  - product-frp-koi.html — Fiberglass figure, blue card (1/1)
  - product-frp-teal.html — Fiberglass figure, blue card (1/1)
  - product-frp-noodles.html — Fiberglass figure, blue card (1/1)
  - product-frp-deer.html — Fiberglass figure, blue card (1/1)
  - product-frp-sheep.html — Fiberglass figure, blue card (1/1)
  - product-frp-cow.html — Fiberglass figure, blue card (1/1)
  - product-frp-goldfish.html — Fiberglass figure, blue card (1/1)

## `product-frp-blue.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-sanya-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery sanya. Watermarked source 61029981.
- Used at:
  - products.html — Ring sculpture, Sanya card (4/5)
  - product-steel-teardrop.html — Ring sculpture, Sanya card (4/5)
  - product-frp-blue.html — Ring sculpture, Sanya card (4/5)
  - product-steel-ring.html — Thumbnail 1 (4/5)
  - product-steel-ring.html — Gallery 1 (4/5)
  - product-steel-ribbon.html — Ring sculpture, Sanya card (4/5)
  - product-steel-anchor.html — Ring sculpture, Sanya card (4/5)
  - product-frp-burger.html — Ring sculpture, Sanya card (4/5)
  - product-frp-pair.html — Ring sculpture, Sanya card (4/5)
  - product-frp-koi.html — Ring sculpture, Sanya card (4/5)
  - product-frp-teal.html — Ring sculpture, Sanya card (4/5)
  - product-frp-noodles.html — Ring sculpture, Sanya card (4/5)
  - product-frp-deer.html — Ring sculpture, Sanya card (4/5)
  - product-frp-sheep.html — Ring sculpture, Sanya card (4/5)
  - product-frp-cow.html — Ring sculpture, Sanya card (4/5)
  - product-frp-goldfish.html — Ring sculpture, Sanya card (4/5)
  - projects.html — Sanya cover (4/5)
  - project-sanya.html — Gallery 1 (4/5)

## `project-sanya-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-pegasus.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Product page. Catalogue item titled 玻璃钢雕塑 on the Chinese site.
- Used at:
  - products.html — Fiberglass pegasus card (1/1)
  - product-phoenix.html — Fiberglass pegasus card (1/1)
  - product-pegasus.html — Thumbnail 1 (1/1)
  - product-pegasus.html — Gallery 1 (1/1)
  - product-horses-xishui.html — Fiberglass pegasus card (1/1)
  - product-garden-baotou.html — Fiberglass pegasus card (1/1)

## `product-pegasus.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029991.
- Used at:
  - products.html — Landmark pylon card (4/5)
  - product-signage-pylon.html — Thumbnail 1 (4/5)
  - product-signage-pylon.html — Gallery 1 (4/5)
  - product-signage-suzhou.html — Landmark pylon card (4/5)
  - product-signage-xiyu.html — Landmark pylon card (4/5)
  - product-signage-nantong.html — Landmark pylon card (4/5)
  - product-signage-huimin.html — Landmark pylon card (4/5)
  - projects.html — Landmark pylon cover (4/5)
  - project-pylon.html — Gallery 1 (4/5)

## `project-pylon-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-jiande-ribbon-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery jiande-ribbon. Watermarked source 61030009.
- Used at:
  - products.html — Abstract metal sculpture, Jiande card (4/5)
  - product-steel-teardrop.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-blue.html — Abstract metal sculpture, Jiande card (4/5)
  - product-steel-ring.html — Abstract metal sculpture, Jiande card (4/5)
  - product-steel-ribbon.html — Thumbnail 1 (4/5)
  - product-steel-ribbon.html — Gallery 1 (4/5)
  - product-steel-anchor.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-burger.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-pair.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-koi.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-teal.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-noodles.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-deer.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-sheep.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-cow.html — Abstract metal sculpture, Jiande card (4/5)
  - product-frp-goldfish.html — Abstract metal sculpture, Jiande card (4/5)
  - project-jiande-ribbon.html — Gallery 2 (4/5)

## `project-jiande-ribbon-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-xishui-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery xishui. Watermarked source 61030006.
- Used at:
  - products.html — Horse group, Xishui County card (4/5)
  - product-phoenix.html — Horse group, Xishui County card (4/5)
  - product-pegasus.html — Horse group, Xishui County card (4/5)
  - product-horses-xishui.html — Thumbnail 1 (4/5)
  - product-horses-xishui.html — Gallery 1 (4/5)
  - product-garden-baotou.html — Horse group, Xishui County card (4/5)
  - projects.html — Xishui County, Hubei cover (4/5)
  - project-xishui.html — Gallery 1 (4/5)

## `project-xishui-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-yantai-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery yantai. Watermarked source 61029978.
- Used at:
  - products.html — Anchor sculpture, Yantai card (4/5)
  - product-steel-teardrop.html — Anchor sculpture, Yantai card (4/5)
  - product-frp-blue.html — Anchor sculpture, Yantai card (4/5)
  - product-steel-ring.html — Anchor sculpture, Yantai card (4/5)
  - product-steel-ribbon.html — Anchor sculpture, Yantai card (4/5)
  - product-steel-anchor.html — Thumbnail 1 (4/5)
  - product-steel-anchor.html — Gallery 1 (4/5)
  - projects.html — Bajiawan, Yantai, Shandong cover (4/5)
  - project-yantai.html — Gallery 1 (4/5)

## `project-yantai-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-burger.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass hamburger card (1/1)
  - product-frp-burger.html — Thumbnail 1 (1/1)
  - product-frp-burger.html — Gallery 1 (1/1)

## `product-frp-burger.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-pair.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass figures, a pair card (1/1)
  - product-frp-pair.html — Thumbnail 1 (1/1)
  - product-frp-pair.html — Gallery 1 (1/1)

## `product-frp-pair.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-suzhou-03.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery suzhou. Watermarked source 61029973.
- Used at:
  - products.html — Tree-form steel frame, Suzhou card (4/5)
  - product-signage-pylon.html — Tree-form steel frame, Suzhou card (4/5)
  - product-signage-suzhou.html — Thumbnail 1 (4/5)
  - product-signage-suzhou.html — Gallery 1 (4/5)
  - product-signage-xiyu.html — Tree-form steel frame, Suzhou card (4/5)
  - product-signage-nantong.html — Tree-form steel frame, Suzhou card (4/5)
  - product-signage-huimin.html — Tree-form steel frame, Suzhou card (4/5)
  - project-suzhou.html — Gallery 3 (4/5)

## `project-suzhou-03.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-koi.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑. Descriptive name, not an official model name.
- Used at:
  - products.html — Fiberglass koi card (1/1)
  - product-frp-koi.html — Thumbnail 1 (1/1)
  - product-frp-koi.html — Gallery 1 (1/1)

## `product-frp-koi.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-nantong-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery nantong. Watermarked source 61029998.
- Used at:
  - products.html — Highway interchange, Nantong card (4/5)
  - product-signage-pylon.html — Highway interchange, Nantong card (4/5)
  - product-signage-suzhou.html — Highway interchange, Nantong card (4/5)
  - product-signage-xiyu.html — Highway interchange, Nantong card (4/5)
  - product-signage-nantong.html — Thumbnail 1 (4/5)
  - product-signage-nantong.html — Gallery 1 (4/5)
  - product-signage-huimin.html — Highway interchange, Nantong card (4/5)
  - projects.html — Highway interchange, Nantong, Jiangsu cover (4/5)
  - project-nantong.html — Gallery 1 (4/5)

## `project-nantong-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-teal.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass figure, teal card (1/1)
  - product-frp-teal.html — Thumbnail 1 (1/1)
  - product-frp-teal.html — Gallery 1 (1/1)

## `product-frp-teal.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-noodles.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass noodle bowl card (1/1)
  - product-frp-noodles.html — Thumbnail 1 (1/1)
  - product-frp-noodles.html — Gallery 1 (1/1)

## `product-frp-noodles.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-deer.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass deer card (1/1)
  - product-frp-deer.html — Thumbnail 1 (1/1)
  - product-frp-deer.html — Gallery 1 (1/1)

## `product-frp-deer.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-sheep.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass sheep card (1/1)
  - product-frp-sheep.html — Thumbnail 1 (1/1)
  - product-frp-sheep.html — Gallery 1 (1/1)

## `product-frp-sheep.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-cow.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass cow card (1/1)
  - product-frp-cow.html — Thumbnail 1 (1/1)
  - product-frp-cow.html — Gallery 1 (1/1)

## `product-frp-cow.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `product-frp-goldfish.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Catalogue item titled only 玻璃钢雕塑.
- Used at:
  - products.html — Fiberglass goldfish card (1/1)
  - product-frp-goldfish.html — Thumbnail 1 (1/1)
  - product-frp-goldfish.html — Gallery 1 (1/1)

## `product-frp-goldfish.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-huimin-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery huimin. Watermarked source 61030018.
- Used at:
  - products.html — Engraved scroll sign card (4/5)
  - product-signage-pylon.html — Engraved scroll sign card (4/5)
  - product-signage-suzhou.html — Engraved scroll sign card (4/5)
  - product-signage-xiyu.html — Engraved scroll sign card (4/5)
  - product-signage-nantong.html — Engraved scroll sign card (4/5)
  - product-signage-huimin.html — Thumbnail 1 (4/5)
  - product-signage-huimin.html — Gallery 1 (4/5)
  - projects.html — Huimin County, Binzhou cover (4/5)
  - project-huimin.html — Gallery 1 (4/5)

## `project-huimin-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-jiande-teardrop-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery jiande-teardrop. Watermarked source 61030011.
- Used at:
  - product-steel-teardrop.html — Thumbnail 2 (4/5)
  - product-steel-teardrop.html — Gallery 2 (4/5)
  - project-jiande-teardrop.html — Gallery 2 (4/5)

## `project-jiande-teardrop-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `monument-standin-detail.jpg`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: TODO stand-in detail. Not a confirmed monument photograph.
- Used at:
  - product-monument-standin.html — Thumbnail 3 (1/1)
  - product-monument-standin.html — Gallery 3 (1/1)

## `monument-standin-detail.webp`

- Current size: 600×800
- Recommended replacement: 1600x1600
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029958.
- Used at:
  - product-figure-chamdo.html — Thumbnail 2 (4/5)
  - product-figure-chamdo.html — Gallery 2 (4/5)
  - project-chamdo.html — Gallery 2 (4/5)

## `project-chamdo-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-03.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029959.
- Used at:
  - product-figure-chamdo.html — Thumbnail 3 (4/5)
  - product-figure-chamdo.html — Gallery 3 (4/5)
  - project-chamdo.html — Gallery 3 (4/5)

## `project-chamdo-03.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-04.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029960.
- Used at:
  - product-figure-chamdo.html — Thumbnail 4 (4/5)
  - product-figure-chamdo.html — Gallery 4 (4/5)
  - project-chamdo.html — Gallery 4 (4/5)

## `project-chamdo-04.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-05.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029961.
- Used at:
  - product-figure-chamdo.html — Thumbnail 5 (4/5)
  - product-figure-chamdo.html — Gallery 5 (4/5)
  - project-chamdo.html — Gallery 5 (4/5)

## `project-chamdo-05.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-06.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029962.
- Used at:
  - product-figure-chamdo.html — Thumbnail 6 (4/5)
  - product-figure-chamdo.html — Gallery 6 (4/5)
  - project-chamdo.html — Gallery 6 (4/5)

## `project-chamdo-06.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-07.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029963.
- Used at:
  - product-figure-chamdo.html — Thumbnail 7 (4/5)
  - product-figure-chamdo.html — Gallery 7 (4/5)
  - project-chamdo.html — Gallery 7 (4/5)

## `project-chamdo-07.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-chamdo-08.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery chamdo. Watermarked source 61029964.
- Used at:
  - product-figure-chamdo.html — Thumbnail 8 (4/5)
  - product-figure-chamdo.html — Gallery 8 (4/5)
  - project-chamdo.html — Gallery 8 (4/5)

## `project-chamdo-08.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029984.
- Used at:
  - product-signage-pylon.html — Thumbnail 2 (4/5)
  - product-signage-pylon.html — Gallery 2 (4/5)
  - project-pylon.html — Gallery 2 (4/5)

## `project-pylon-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-03.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029985.
- Used at:
  - product-signage-pylon.html — Thumbnail 3 (4/5)
  - product-signage-pylon.html — Gallery 3 (4/5)
  - project-pylon.html — Gallery 3 (4/5)

## `project-pylon-03.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-04.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029986.
- Used at:
  - product-signage-pylon.html — Thumbnail 4 (4/5)
  - product-signage-pylon.html — Gallery 4 (4/5)
  - project-pylon.html — Gallery 4 (4/5)

## `project-pylon-04.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-05.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029987.
- Used at:
  - product-signage-pylon.html — Thumbnail 5 (4/5)
  - product-signage-pylon.html — Gallery 5 (4/5)
  - project-pylon.html — Gallery 5 (4/5)

## `project-pylon-05.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-06.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029988.
- Used at:
  - product-signage-pylon.html — Thumbnail 6 (4/5)
  - product-signage-pylon.html — Gallery 6 (4/5)
  - project-pylon.html — Gallery 6 (4/5)

## `project-pylon-06.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-07.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029989.
- Used at:
  - product-signage-pylon.html — Thumbnail 7 (4/5)
  - product-signage-pylon.html — Gallery 7 (4/5)
  - project-pylon.html — Gallery 7 (4/5)

## `project-pylon-07.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-pylon-08.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery pylon. Watermarked source 61029990.
- Used at:
  - product-signage-pylon.html — Thumbnail 8 (4/5)
  - product-signage-pylon.html — Gallery 8 (4/5)
  - project-pylon.html — Gallery 8 (4/5)

## `project-pylon-08.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-jiande-ribbon-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery jiande-ribbon. Watermarked source 61030008.
- Used at:
  - product-steel-ribbon.html — Thumbnail 2 (4/5)
  - product-steel-ribbon.html — Gallery 2 (4/5)
  - projects.html — Jiande, Hangzhou — horse group cover (4/5)
  - project-jiande-ribbon.html — Gallery 1 (4/5)

## `project-jiande-ribbon-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-jiande-ribbon-03.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery jiande-ribbon. Watermarked source 61030010.
- Used at:
  - product-steel-ribbon.html — Thumbnail 3 (4/5)
  - product-steel-ribbon.html — Gallery 3 (4/5)
  - project-jiande-ribbon.html — Gallery 3 (4/5)

## `project-jiande-ribbon-03.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-xishui-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery xishui. Watermarked source 61030005.
- Used at:
  - product-horses-xishui.html — Thumbnail 2 (4/5)
  - product-horses-xishui.html — Gallery 2 (4/5)
  - project-xishui.html — Gallery 2 (4/5)

## `project-xishui-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-suzhou-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery suzhou. Watermarked source 61029972.
- Used at:
  - product-signage-suzhou.html — Thumbnail 2 (4/5)
  - product-signage-suzhou.html — Gallery 2 (4/5)
  - project-suzhou.html — Gallery 2 (4/5)

## `project-suzhou-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-suzhou-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery suzhou. Watermarked source 61029974.
- Used at:
  - product-signage-suzhou.html — Thumbnail 3 (4/5)
  - product-signage-suzhou.html — Gallery 3 (4/5)
  - projects.html — Suzhou cover (4/5)
  - project-suzhou.html — Gallery 1 (4/5)

## `project-suzhou-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-nantong-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery nantong. Watermarked source 61029997.
- Used at:
  - product-signage-nantong.html — Thumbnail 2 (4/5)
  - product-signage-nantong.html — Gallery 2 (4/5)
  - project-nantong.html — Gallery 2 (4/5)

## `project-nantong-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-ningdu-01.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery ningdu. Watermarked source 61029993.
- Used at:
  - projects.html — Ningdu County, Ganzhou, Jiangxi cover (4/5)
  - project-ningdu.html — Gallery 1 (4/5)

## `project-ningdu-01.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `project-yantai-02.jpg`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Project gallery yantai. Watermarked source 61029979.
- Used at:
  - project-yantai.html — Gallery 2 (4/5)

## `project-yantai-02.webp`

- Current size: 600×800
- Recommended replacement: 1200x1500
- Fit / position: cover / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `about-workshop-people.jpg`

- Current size: 600×800
- Recommended replacement: 1600x2000
- Fit / position: cover / center 40%
- Note: About page. Same source frame as story-workshop; separate file so each slot can be replaced.
- Used at:
  - about.html — Workshop floor (4/5)

## `about-workshop-people.webp`

- Current size: 600×800
- Recommended replacement: 1600x2000
- Fit / position: cover / center 40%
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `wechat-qr.jpg`

- Current size: 686×686
- Recommended replacement: 800x800
- Fit / position: contain / center center
- Note: TODO: confirm this QR code is still the one the company uses.
- Used at:
  - quote.html — WeChat QR (1/1)

## `wechat-qr.webp`

- Current size: 686×686
- Recommended replacement: 800x800
- Fit / position: contain / center center
- Note: Derived from the jpg. After you replace the jpg, run python3 scripts/webp.py.
- Used at:

## `logo.png`

- Current size: 1395×740
- Recommended replacement: 1400x740
- Fit / position: contain / left center
- Note: Single logo file. Overwrite images/logo.png only. There is no webp sibling. Current theme hides it in the header and shows it on the about page.
- Used at:
  - about.html and every page header (hidden until --logo-display is block) — Logo slot, CSS variable --logo-image (2/1)

## `PENDING`

- Current size: none
- Recommended replacement: 1600x1200
- Fit / position: cover / center center
- Note: TODO: no photograph. Architectural stone is pending confirmation. Do not reuse an unrelated sculpture.
- Used at:
  - category-architectural.html — Category image (4/3)
  - category-religious.html — Category image (4/3)
  - index.html — Architectural Stone category tile (4/3)
  - index.html — Religious and Figure Statues category tile (4/3)
  - category-garden.html — Garden fountain photograph (4/3)
  - category-garden.html — Stone lion statue photograph (4/5)
  - wholesale.html — Downloadable catalogue ()
