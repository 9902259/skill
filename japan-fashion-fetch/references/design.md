# Magazine-style page design: measured parameters and trial results

From building one girly-magazine report page (78 brands, 356 new products + 22 bestsellers) through many design rounds, November–December 2026. Parameters below were measured from the live sites' CSS/JS, not eyeballed.

## LARME (larme.co) — colour and motion

- Ink is grey-purple `#64646E`, not black. Accent mizuiro `#8CAABE`. Pinks are misty: `#F6DEEA`, `#F3D3E3`. White ground.
- Type: Forum (serif) for display Latin/numerals, Poppins for small labels, Noto Sans JP for Japanese.
- Entrance: `fadeFromBottom` — translateY 20px → 0, 0.64s ease-in-out, staggered delays (0 / 0.18 / 0.24 / 0.36s). `fadeFromLeft` / `fadeFromRight` at ±24px. `popUp`: translateY 24px scale .92 → scale 1.02 → 1, good for bestseller cards and badges. `shine`: a light sweep, good on a masthead or No. 1 badge.
- Hover transitions run 0.24–0.32s ease-out. Nothing is fast or bouncy except popUp.

## sweet (sweetweb.jp) — motion and interaction

- Scroll ticker: a horizontal marquee strip whose movement is driven by page scroll (their `scrollTicker`), slow and elegant between sections.
- Main visual: fade slider, 600ms crossfade, ~5s per slide, with thumbnail navigation and an index counter in `01 / 12` form.
- Horizontal product rails work well with that same index counter (updated live while scrolling), prev/next round arrow buttons, and scroll-snap dots. Dots must stay on one line: one dot per page of visible width, capped around 9, active dot an elongated capsule in the section colour. (33 per-item dots wrapping to two rows was the failure this fixes.) Counter on one baseline: `01 / 33`, not stacked.
- sweet palette anchors seen in its CSS: cream `#f7f2e9`, dusty pink `#d8b9b9`, ink `#181818` — warmer and dustier than LARME.

## What the page structure settled into

- Cover first screen: two different models' official shots spliced magazine-cover style, masthead, issue line, cover lines, barcode/sticker details; elements never cover the models; on mobile the two photos are side-by-side halves, no overlap, no rotation, full viewport height (dvh).
- Default view by style, one section per style, inside it clothing → accessories (including bags) → shoes → other; toggle to a simplified by-shop list. Toggle at the cover's top-right, not sticky.
- No stats block, no search/filter toolbar, no editor's-memo boxes — all three were tried and removed as "not a magazine".
- Product card click opens the official page; a ＋ button adds to a wishlist (localStorage, entry at cover bottom and footer). Card order for scanning: image → name → price → description → specs.
- Slow pink / mizuiro / cream animated gradients on cover and sections; final cycle lengths 13s cover / 15s sections / 7s gradient title text (half the original). `prefers-reduced-motion` disables gradients, reveals, and floating elements.
- Descriptions: translate the official intro where one exists; many brands publish no intro text, only material/size tables, so short type/feature blurbs fill the rest. Templated blurbs (the same "top featuring X, now on pre-order" sentence repeated) read badly — rewrite magazine-style.

## Design-skill trials (eleven skills, parallel versions, same content)

Kept and merged, in order: editorial (serif hierarchy, 8pt spacing rhythm, line-height 1.8–1.9 for leisurely reading), better-typography (rem role scale display/title/body/caption/fine; line-height by role — masthead 1.1, titles 1.25–1.3, body 1.6; em letter-spacing; tabular-nums for prices; text-wrap balance/pretty; fix fake bold by using weights the font actually has), visual-hierarchy (four levels, ≥1.5× size steps, deep pink reserved for the one primary action and BEST No. 1, decoration de-noised), color-palette (four brand colours expanded to 11-step scales mapped to semantic tokens; even sections mizuiro-led; dark mode by lightness inversion keeping AA), art-direction (asymmetric diptych crops, issue-number watermark, vertical Japanese cover text, warm photo grade), animation-on-scroll (IntersectionObserver reveal, once only).
Rejected as not fitting the fashion theme: ui-ux-pro-max (Swiss grid, too cold), article-magazine (warm paper long-read, wrong register). Also trialled, not merged: design-critique (useful diagnosis list), cover-design (loud cover language), lookbook-designer (quiet plate layout).

Conflict rulings that worked when merging:

- Art-direction asymmetry vs visual-hierarchy single focal point: art direction governs cover/section image composition only; hierarchy governs text levels and accent colour. Watermark and vertical text stay low-contrast.
- Colour tokens vs existing CSS variables: map the generated scales onto existing semantic variables; do not change framework. Accent usage obeys hierarchy restraint.
- Scroll reveal vs hierarchy: reveal once, gently, staggered — if everything animates, nothing stands out.
- Desktop asymmetry vs mobile: at ≤640px always side-by-side equal width, no rotation, no overlap; asymmetry is desktop-only.

## Full-screen paging pattern (from a jp-fashion-magazine skill)

A second, more playful architecture that was layered on afterwards:

- One full-screen page per sub-style, split finely (mizuiro and tenshi-kaiwai separate; jirai split pink-black / black-white / pure black). Each page has its own main colour; dopamine colours ordered by hue harmony (coral, orange, yellow, green, blue, pale blue, lavender, magenta, pink, deep red). Ruling when combined with LARME mist colours: page ground and text stay misty, dopamine colour is accent only (rail, headings, badges, transitions).
- Left rail: 6px coloured segments per page; current page is an 18px liquid-glass capsule that moves continuously and interpolates colour between neighbours; click a segment to jump; press-drag to scrub with a glass bubble showing page number/name; capsule squashes `scale(1.3,.97)` while dragging; hit area expanded 14px via `::before`.
- Scroll-linked engine: global `pos` chasing target `tg` in rAF, `pos += (tg-pos)*(1-exp(-dt*k))`, k=3 (k=9 while dragging the rail); wheel `dy/(innerHeight*1.1)`; touch 1:1 `dy/(innerHeight*.85)`, fast flick (>0.4px/ms) turns the page; on release snap `round(tg + sign(d)*.35)`. Page content scrolls first; page turns only at the edge.
- Transitions: each adjacent pair gets a different one (push up, scale, 3D flip, circle expand, diagonal slide, blur fade, horizontal wipe, diamond expand, slide from right…); progress is scroll progress (smoothstep) so reversing scroll rewinds. Leaving page: `scale(1-.06s)` + `brightness(1-.45s)`. N pages need N−1 transitions.
- Themed floating elements per page, bound to transition progress (mizuiro 🩵💧🫧 rising, tenshi 🪽🤍🕊️ rising, pink-black 🎀🩷🖤 diagonal, pure black 🖤🥀⛓️ rising, black-white 🖤🤍◆✦ falling…). Index = the page being entered, not the previous page — an off-by-one here is easy and was hit once.
- Liquid glass: translucent gradient + `backdrop-filter: blur(10–18px) saturate(1.7–2.2)` (write `-webkit-` too) + 1px white edge + inset highlight/shadow + outer shadow; selected state `color-mix(in srgb, var(--c) 82%, transparent)`; button press spring `cubic-bezier(.34,1.56,.64,1)`. Do not rely on SVG refraction filters (partial browser support).
- iOS details, all with graceful degradation: `apple-mobile-web-app-*` meta, dynamic `theme-color` per page (page ground must be a solid colour), `-webkit-tap-highlight-color`, `overscroll-behavior:none`, `env(safe-area-inset-*)`, gyroscope tilt driving glass highlight (`DeviceOrientationEvent.requestPermission()` must be called inside the first user gesture; fall back to pointer position), `<input type=checkbox switch>` label click for iOS 18+ haptics (must be inside a gesture handler). These may be restricted in embedded pages; say plainly when they could not be tested on a real device.
- Style is decided by colour + accessories, not by the garment: the same dress in white is tenshi, in pink-black is jirai. The Chinese soft-girl style has no single Japanese equivalent; closest are yurufuwa, fuwakawa, yumekawa.
- Pitfalls: nav order must match DOM order; page count always from data length, never hard-coded; page numbers `padStart(2,"0")`; embedded-page CSP may block external images/scripts (only some CDNs and Google Fonts), so images may need to be shrunk (~520px wide, JPEG q≈72) and base64-embedded, single file under ~16MB; do not store essential state in localStorage; alert/confirm do not work in embedded pages.
- Image rights differ by context: for a style-lookbook page, use only images the user provided and offer inspiration-brand image-search links instead of scraping brand sites; for a brand-tracking report, the official product image per item is the requirement (see `image-recovery.md`). Do not mix the two rules.
