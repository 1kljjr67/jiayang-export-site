# Jiayang Sculpture — export site

English and Chinese static site for Quyang Jiayang Garden Sculpture Co., Ltd. (曲阳县嘉阳园林雕塑有限公司).

The home page, header and footer use the approved v2 stone-and-steel direction. `css/theme.css` starts with that `:root` (marble, vermilion, steel, Cormorant Garamond, Geist). Inner pages keep their previous layouts and pick up the new palette and type through the alias tokens (`--color-*`, `--font-*`, `--u-*`) in the same file. Product list, product detail and quote layouts are waiting for a separate design pass.

## Preview locally

No install step. From this folder:

```bash
python3 -m http.server 8080
```

Open http://localhost:8080 . The language switch is in the header (English by default). The choice is stored in `localStorage` under `jy-lang`. A URL can force it with `?lang=zh` or `?lang=en`.

Rebuild pages and images after editing copy in `scripts/content.py`:

```bash
python3 scripts/build.py
```

There is no public preview URL from this environment. Host the folder on any static host (Netlify, Vercel, GitHub Pages, S3). `index.html` is the site root.

## Theme

Edit **only** `css/theme.css` to change the look. `css/style.css` references `var(--…)` and does not set colors, font families, type sizes, spacing, radii, shadows, borders or textures.

The current theme is the approved prototype: Inter for English, Noto Sans SC for Chinese, jade accent, black and white bands. A stone palette, serif headings, a red seal and chiseled textures are not confirmed. When they are, change values here and leave `style.css` alone.

| What you want | What to change |
| --- | --- |
| Stone or seal colours | `--color-accent`, `--color-accent-hover`, `--color-accent-soft`, `--color-bg`, `--color-bg-muted`, `--color-ink`, `--color-black`, `--grad-*` |
| Serif headings | `--font-heading` (and `--font-serif`). Point the `@import` at the top of `theme.css` at the new font. |
| Chinese type | The `html[lang="zh"]` block at the bottom of `theme.css` |
| Type scale | `--text-*`, `--weight-*`, `--leading-*`, `--tracking-*` |
| Spacing | `--s-*` (named by the current pixel size) and the `--pad-*` / `--gap-*` tokens that point at them |
| Radii | `--radius-*` |
| Shadows | `--shadow-*` |
| Borders | `--border-width`, `--border-width-strong`, `--border-width-dashed` |
| Chiseled texture or paper background | `--texture-page`, `--texture-dark`, `--texture-hero`, `--texture-photo`. Set one to `url("../images/your-texture.png")`. Use a fixed file name. `--texture-size` and `--texture-repeat` control how it tiles. |
| Motion | `--duration-*`, `--ease-out`, `--blur-*`, `--rise` |
| Show the seal in the header | `--logo-display: block` and `--logo-height` |

Breakpoints cannot use variables in CSS. They are the `@media` widths in `css/style.css`: 1180px (nav collapses), 1000px (grids stack), 760px (phone).

### Logo slot

One file: `images/logo.png`.

It is painted by `--logo-image` in `theme.css`. The header mark and the about-page mark are the same slot (class `site-logo`). The current theme hides the header mark (`--logo-display: none`) so the approved text wordmark stays, and shows the file on the about page (`--logo-about-display: block`). There is no WebP sibling. Overwrite `images/logo.png` and both places update. Do not add a second logo file.

### Full variable list

Every custom property in `css/theme.css` is listed below. Comments in that file are the source of truth if the two drift.

## Images

All photographs are in `images/` with fixed names. See `IMAGES.md` and `images.csv` for each file, where it is used, the current pixel size, and the recommended replacement size and aspect ratio.

- Product and project photos are a pair: `name.jpg` (master) and `name.webp`.
- Frames use `object-fit` and `object-position`, so a new file with a different ratio is cropped, not stretched.
- To swap a photo, overwrite the jpg (same file name), then run `python3 scripts/webp.py`. Browsers that support WebP keep the old webp until you do this. You can also overwrite both files yourself.
- The files are watermarked. Originals from the factory replace them the same way.
- Slots marked `PENDING` in the manifest have no file. Do not drop an unrelated sculpture into those frames.

## Form

The quote page is contact-first: phone, email, WhatsApp, the WeChat QR, and the factory address, then a short note. The note has three fields (name, email or WhatsApp, what you want made) and up to three reference photos. It posts only when `data-endpoint` on the form is a real `https://` URL (Formspree, for example `https://formspree.io/f/xxxxxxxx`) or the word `netlify` on Netlify (`data-netlify="true"` is already set). Until then, Send opens an email to 397816861@qq.com. The photos cannot ride along in that email; the message asks the sender to attach them.

## TODO for the owner

1. Replace watermarked photographs with originals. Keep the file names. See `IMAGES.md`.
2. Monument photographs. The Monuments category (纪念碑) uses the closest existing work as a stand-in (the Ningdu figure). It is not a confirmed monument. Replace `images/category-monuments-standin.jpg` and `images/monument-standin-detail.jpg`.
3. Architectural stone (Roman columns, marble fireplace mantels) is on the site and marked pending confirmation. There is no photograph.
4. Religious and figure statues. The Chamdo case (西藏昌都市) is now a product: a painted wheel of the eight auspicious symbols. Its material is not stated on the source page. A broader religious catalogue, including a marble statue, is still not confirmed.
5. Garden fountain and stone lion statue are mentioned as work that can be quoted. There is no photograph of either.
6. Confirm whether +86 18203128981 has WhatsApp. The quote page shows the WhatsApp card and links to https://wa.me/8618203128981. The owner has not confirmed that this number is on WhatsApp. Do not treat that link as verified.
7. Official product names. Fiberglass pieces are titled 玻璃钢雕塑 on the current Chinese site. The English names describe the photographs.
8. Materials for installed (case) pieces are not printed on the current site. On a product page those cells say On request / 详询. Do not fill them until the factory confirms the material.
9. Finish, lead time, minimum order, size and price. No numbers are published. The spec table says On request / 详询, and price says Quote on request / 详询报价. Do not invent them.
10. Formal project names. Cases use the place labels from the current site. Two different cases are both titled 杭州建德市 there; this site shows them as separate pages.
11. Downloadable wholesale catalogue. The button does not pretend to download a file.
12. Installer names, if any should be recommended. None are listed.
13. Quote form endpoint: Formspree URL or Netlify. See the comment in `quote.html`. Until then the note opens an email and cannot attach the photos.
14. The four-step line on product pages and on the quote page (“Quote, drawing and clay model approval, carving, crating and shipping”) is marked draft. Confirm the wording with the factory.
15. Production domain. Canonical URLs, Open Graph and `sitemap.xml` use `https://jiayangdiaosu.com`. If the export site lives elsewhere, change `SITE_URL` in `scripts/content.py` and rebuild.
16. Google Analytics 4 id and Google Ads conversion id. Commented slots are in every page head.
17. Social profile URLs for YouTube, Instagram, Pinterest and TikTok. Footer links are `#`.
18. Returns and refund policy. The page is a placeholder. It must sit alongside the Australian Consumer Law. Do not publish a blanket refusal of refunds or returns.
19. WeChat QR (`images/wechat-qr.jpg`) is the code from the current site. Confirm it is still the one you use.
20. Logo. `images/logo.png` is the mark from the current site. Replace that file if the seal changes. Set `--logo-display: block` in `theme.css` when it should appear in the header.
21. The line on the old Chinese about page that compared registered capital with other firms in the province is not repeated here.

## Pages

Home, products (filter plus a page per piece), six category URLs that redirect to `products.html?cat=`, custom orders, projects and a page per case, wholesale, shipping and installation, about, quote, and returns. Home category cards link to `products.html?cat=`.

## Variable index

Generated from `css/theme.css`.

### color

- `--color-bg`
- `--color-bg-muted`
- `--color-ink`
- `--color-ink-soft`
- `--color-black`
- `--color-white`
- `--color-on-dark`
- `--color-mute`
- `--color-mute-dark`
- `--color-line`
- `--color-line-dark`
- `--color-spec-line`
- `--color-mobile-rule`
- `--color-accent`
- `--color-accent-hover`
- `--color-accent-soft`
- `--color-focus`
- `--color-whatsapp`
- `--color-whatsapp-hover`
- `--color-whatsapp-ink`
- `--color-placeholder`
- `--color-placeholder-light`
- `--color-draft-border`
- `--color-draft-border-light`
- `--color-drop-border`
- `--color-step`
- `--color-hero-lede`
- `--color-story-copy`
- `--color-btn-on-dark`
- `--color-btn-on-dark-ink`
- `--color-btn-on-dark-hover`
- `--color-success-bg`
- `--color-success-ink`
- `--color-photo-fallback`
- `--color-nav`
- `--color-nav-scrolled`
- `--color-nav-border`
- `--color-link`
- `--color-lang-track`
- `--color-menu`
- `--color-subnav`
- `--color-subnav-border`
- `--color-dot`
- `--color-dot-on`
- `--color-burger`
- `--color-scrim`

### gradients, textures, backgrounds

- `--bg-page`
- `--bg-dark`
- `--bg-hero`
- `--texture-page`
- `--texture-dark`
- `--texture-hero`
- `--texture-photo`
- `--texture-size`
- `--texture-repeat`
- `--grad-photo-dark`
- `--grad-photo-light`
- `--grad-pending-dark`
- `--grad-pending-light`
- `--grad-story-scrim`

### type

- `--font-sans`
- `--font-zh`
- `--font-serif`
- `--font-heading`
- `--font-body`
- `--weight-regular`
- `--weight-medium`
- `--weight-semibold`
- `--leading-body`
- `--leading-heading`
- `--leading-lede`
- `--leading-tile`
- `--leading-step`
- `--leading-caption`
- `--leading-ui`
- `--leading-tight`
- `--leading-copy`
- `--leading-note`
- `--leading-flag`
- `--leading-buy`
- `--leading-seg`
- `--tracking-body`
- `--tracking-heading`
- `--tracking-brand`
- `--tracking-lede`
- `--tracking-tile`
- `--tracking-fact`
- `--tracking-card`
- `--tracking-eyebrow`
- `--tracking-zh`
- `--text-2xs`
- `--text-xs`
- `--text-sm`
- `--text-md`
- `--text-base`
- `--text-base-mobile`
- `--text-lg`
- `--text-xl`
- `--text-2xl`
- `--text-brand`
- `--text-brand-scrolled`
- `--text-nav`
- `--text-nav-mobile`
- `--text-button`
- `--text-button-sm`
- `--text-button-card`
- `--text-chip`
- `--text-h1`
- `--text-h1-hero`
- `--text-h1-buy`
- `--text-h2`
- `--text-h3`
- `--text-tile`
- `--text-tile-wide`
- `--text-tile-mobile`
- `--text-lede`
- `--text-step-story`
- `--text-step-story-copy`
- `--text-panel`
- `--text-card-title`
- `--text-project`
- `--text-pg`
- `--text-fact`
- `--text-step`
- `--text-side`
- `--text-step-sm`
- `--s-0`
- `--s-2`
- `--s-3`
- `--s-4`
- `--s-6`
- `--s-8`
- `--s-10`
- `--s-11`
- `--s-12`
- `--s-13`
- `--s-14`
- `--s-15`
- `--s-16`
- `--s-18`
- `--s-20`
- `--s-22`
- `--s-24`
- `--s-26`
- `--s-28`
- `--s-30`
- `--s-32`
- `--s-34`
- `--s-36`
- `--s-38`
- `--s-40`
- `--s-44`
- `--s-48`
- `--s-56`
- `--s-64`
- `--s-70`
- `--s-72`
- `--s-80`
- `--s-84`
- `--s-90`
- `--s-96`
- `--s-100`
- `--s-120`
- `--s-140`
- `--pad-wrap`
- `--pad-nav-x`
- `--pad-button-y`
- `--pad-button-x`
- `--pad-button-sm-y`
- `--pad-button-sm-x`
- `--pad-band`
- `--pad-band-mobile`
- `--pad-statement-top`
- `--pad-statement-bottom`
- `--pad-statement-top-m`
- `--pad-statement-bottom-m`
- `--pad-cta`
- `--pad-cta-mobile`
- `--pad-pagehead-top`
- `--pad-pagehead-bottom`
- `--pad-hero-y`
- `--pad-hero-x`
- `--pad-hero-mobile-top`
- `--pad-hero-mobile-x`
- `--pad-hero-mobile-bottom`
- `--pad-about`
- `--pad-about-mobile`
- `--pad-form`
- `--pad-form-mobile`
- `--pad-side`
- `--pad-panel`
- `--pad-panel-mobile`
- `--pad-card-top`
- `--pad-card-x`
- `--pad-step`
- `--pad-tile-top`
- `--pad-tile-x`
- `--pad-tile-top-m`
- `--gap-nav`
- `--gap-nav-tight`
- `--gap-nav-mobile`
- `--gap-links`
- `--gap-button`
- `--gap-button-inner`
- `--gap-tiles`
- `--gap-facts`
- `--gap-steps`
- `--gap-form`
- `--gap-contacts`
- `--gap-footer`

### layout sizes that themes may loosen

- `--wrap`
- `--wrap-nav`
- `--wrap-prose`
- `--wrap-statement`
- `--wrap-facts`
- `--wrap-lede`
- `--wrap-cta`
- `--wrap-spec`
- `--wrap-panel`
- `--wrap-quote`
- `--wrap-split`
- `--wrap-grid`
- `--nav-h`
- `--nav-h-scrolled`
- `--hero-min-h`
- `--tile-min-h`
- `--tile-wide-min-h`
- `--about-photo-min-h`
- `--about-photo-min-h-m`
- `--step-min-h`
- `--step-min-h-m`
- `--story-h`
- `--story-steps-h`
- `--story-steps-h-m`
- `--story-frame-h`
- `--buy-offset`
- `--proj-card`
- `--caption-max`
- `--pending-max`
- `--about-copy`
- `--footer-copy`
- `--logo-height`
- `--logo-width`
- `--logo-about-height`
- `--logo-about-width`
- `--qr-size`
- `--col-label`
- `--col-unit`
- `--story-bottom`
- `--story-bottom-m`
- `--story-copy-w`
- `--story-copy-max`
- `--story-shot-top`
- `--ratio-hero-mobile`
- `--scale-photo-in`
- `--scale-photo-hover`
- `--scale-about`
- `--scale-hero-img`
- `--scale-story`
- `--story-zoom`
- `--story-shift-x`
- `--story-shift-y`
- `--story-origin`
- `--duration-zoom`
- `--field-min-h`
- `--focus-offset`
- `--burger-size`
- `--burger-bar-w`
- `--burger-bar-h`
- `--dot`
- `--dot-on`
- `--rise`
- `--rise-child`
- `--press-scale`

### radius

- `--radius-xs`
- `--radius-sm`
- `--radius-md`
- `--radius-lg`
- `--radius-xl`
- `--radius-2xl`
- `--radius-pill`
- `--radius-hero`
- `--radius-logo`
- `--radius-dot`

### border

- `--border-width`
- `--border-width-strong`
- `--border-width-dashed`
- `--border-style`
- `--border-style-dashed`
- `--border-style-none`

### shadow

- `--shadow-none`
- `--shadow-lang`
- `--shadow-card`
- `--shadow-project`
- `--shadow-focus`

### logo slot (one file: images/logo.png)

- `--logo-image`
- `--logo-display`
- `--logo-about-display`
- `--logo-fit`
- `--logo-position`
- `--logo-filter`

### image crop / fit

- `--fit-cover`
- `--fit-contain`
- `--pos-center`
- `--pos-story`
- `--pos-high`
- `--pos-left`
- `--pos-hero`

### motion

- `--ease-out`
- `--duration-fast`
- `--duration-ui`
- `--duration-swap`
- `--duration-nav`
- `--duration-hover`
- `--duration-in`
- `--duration-photo`
- `--duration-about`
- `--duration-press`
- `--duration-step`
- `--duration-step-out`
- `--duration-dot`
- `--duration-none`
- `--blur-swap`
- `--blur-nav`
- `--nav-saturate`
- `--delay-2`
- `--delay-3`
- `--delay-4`
- `--delay-5`
- `--delay-step`
- `--opacity-flag`
- `--opacity-dash`
- `--hero-parallax`
- `--tracking-body`
- `--tracking-heading`
- `--tracking-lede`
- `--leading-body`
- `--leading-heading`
- `--leading-lede`
- `--leading-tile`
- `--leading-step`
- `--font-body`
- `--font-heading`
