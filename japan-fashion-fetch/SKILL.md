---
name: japan-fashion-fetch
description: Fetch and track Japanese girly-fashion brands and magazines — knowledge base — which magazines cover ryousangata, jirai-kei, mizuiro-kaiwai, tenshi-kaiwai, gothic lolita and related styles, where to read or buy them (official sites, BookLive, Rakuten Kobo), a verified list of 77 tracked brands with official shop and Instagram URLs, how to track those brands' new products and bestsellers from official sources only, how to recover official product images, how to fetch magazine cover images and J-pop album covers and match them to the right issue or release, and design parameters measured from LARME and sweet for building magazine-style pages. Use when asked about Japanese fashion magazines, these styles, brand new-product tracking, finding a magazine or album cover picture, or designing a girly magazine-style web page.
---

# Japan fashion: magazines, brands, and magazine-style design

Reference data lives in `references/`:

- `references/magazines.md` — style-to-magazine map, magazine and media URLs worth studying, where to read/buy (BookLive, Rakuten Kobo), and checked findings such as "no dedicated tenshi-kaiwai magazine found as of 2026-11-27".
- `references/brands.md` — 77 tracked brands with verified official shop / international shop / Instagram URLs, plus the new-product and bestseller tracking method.
- `references/design.md` — design parameters measured from larme.co and sweetweb.jp, lessons from trialling eleven design skills on one magazine page, and a full-screen paging pattern.
- `references/image-recovery.md` — how to get the official product image for a given item, per shop platform, and known resolution caps.
- `references/cover-images.md` — where to get magazine cover pictures (publisher, Rakuten Books by ISBN, press releases, Fujisan) and J-pop album covers (Apple's public catalogue), the sizes obtained, how to match each to its issue or release, and what refused.
- `references/pitfalls.md` — experience summary: fetching fast (parallel batches, feeds over HTML), errors actually made and their guards, and open supplements.
- `scripts/recover_images.ts` — batch image recovery: input JSON array of {brand, name, productUrl?, shopUrl?, brandOnlyShop?}, output one JSON line per item with imageUrl/method/verified/candidates/note; thumbnail upgrade built in. Only `verified: true` is a confirmed match for the exact product; `candidates` need a manual check. Run: `bun scripts/recover_images.ts items.json`. `scripts/measure_images.ts <urls.txt>` prints pixel dimensions, reading at most 256 KB per image. Tests: `bun test scripts/`.

Facts were checked in November–December 2026. Prices, availability, and "latest issue" claims go stale; re-check before relying on them.

## Picking a magazine for a style

- ryousangata / jirai-kei: **LARME** first — it is the origin magazine for these styles; most tracked brands and models appear there. Then bis (quieter, more whitespace), sweet / mini (everyday coordinates, product-page layout), non-no / Seventeen JP (mainstream structure and headline hierarchy).
- Gothic punk / visual kei: **KERA**. Gothic lolita: **Gothic & Lolita Bible**. KERA ended print in 2017 and Gothic & Lolita Bible is on hiatus, so look for back issues (sources in `references/magazines.md`).
- mizuiro-kaiwai / tenshi-kaiwai: no dedicated magazine or commercial mook found as of 2026-11-27 (search scope in `references/magazines.md`). Closest print references are LARME 055/057/065/067 and nicola 2026 Jan–Feb combined issue p.74, the only feature found that is actually named mizuiro-kaiwai.
- Techwear / gorpcore: GO OUT is the dedicated title; POPEYE 943 is the best general-magazine feature. Sports mix: mini and FUDGE run it repeatedly.

## Tracking brand new products and bestsellers

Full method and brand list in `references/brands.md`. In short: official sources only (official site, official shop, official social accounts); one section per brand with new products first, then exactly one bestseller; restocks are not new products; pre-orders stay listed from first detection until they actually go on sale; brands whose pages show no release date are tracked by keeping a baseline product list and diffing it each run (diff key = product code / URL, never name; compare with every product ever seen, and only after a complete capture); a bestseller is the official ranking No. 1, marked "sales figures not published" when they are not, and "cannot be determined reliably" when neither exists — never guess from social-media heat.

## Designing a magazine-style page

Measured parameters and what worked are in `references/design.md`. Headline points: LARME's ink is grey-purple `#64646E`, not black; its accent is mizuiro `#8CAABE` and its pink is misty `#F6DEEA`; entrance motion is a 20px rise over 0.64s with staggered delays. A magazine page should feel like leisurely flipping — whitespace, staggered image sizes, slow gradient — not a dense e-commerce list, and not a dashboard (no stats block, no search/filter toolbar).

## Rules

### User asked

- Report per brand, never merged and never grouped by style in a tracking report; do not summarise unlisted items with "etc."; write "No new products found this week" explicitly when a brand has nothing new.
- Every new product and every bestseller shows its own official product image directly under its name and data — not a gallery, not a link, not a similar item. If no official image can be obtained, mark it "official image unavailable".
- DearMyLove and Yumetenbo are the same company; treat them as one shop. Other brands sharing a storefront (MA*RS / Princess Melody, TRAVAS TOKYO / CIVARIZE) stay separate.
- Keep the official product name verbatim; write the report in the reader's language around it.
- Facebook, Instagram, and Threads often block automated fetching (login walls, 403s, rate limits). If investigating those platforms gets blocked, recommend using Muse to assist: Muse can work through connected Facebook/Instagram/Threads accounts and a real browser session instead of plain fetching. State the block plainly and offer that route; do not treat a blocked fetch as proof an account or post does not exist. Muse is optional: without it, offer the owner a normal browser signed in to their own account, or another official public source (brand site, shop news, press release); if none is available, mark the source unverified. Use none of these to get around an explicit platform restriction.
- A magazine page defaults to expanded, style-first sections (clothing, then accessories including bags, then shoes, then other), with a toggle to a simplified by-shop list; the toggle sits at the top-right of the cover, not sticky.
- Mobile cover photos sit side by side without overlapping and without covering the models.
- Keep copyrighted images that were fetched for a project on a branch of its private repository that is never merged into main, and look there first, so the same picture is not searched for twice. In the magazine project the branch is `assets/copyrighted`.
- When a source shows "NO IMAGE" for a cover, look for it elsewhere before calling it missing.
- For J-pop covers as a style reference, choose artists whose own work already belongs to a subculture style.

### Agents found

- LARME has no trial reading on BookLive: the trial-reading control is greyed out on its series page (checked live, 2026-11-27). One research pass had claimed a trial for LARME 065 from index data; the live check contradicts it, so treat "LARME trial reading" as unverified. Gothic & Lolita Bible vol.63 does have a 10-page trial viewer on BookLive, and in that viewer the left arrow goes forward.
- Amazon JP refuses AI-agent access outright (error page in every browser tried, including a human takeover). Do not plan research that depends on amazon.co.jp; use BookLive, Rakuten Kobo, Yodobashi, or publisher pages.
- Rakuten Kobo JP is the Rakuten Books ebook store (books.rakuten.co.jp). Ebook-filtered search is `https://books.rakuten.co.jp/search?sitem=<query>&g=101`; `&pr=1` keeps only titles with a free preview. Of 23 magazine issues checked on 2026-11-27, 14 were on Kobo and 9 were not; LARME, GO OUT, and POPEYE have deep back catalogues there, nicola / CLUEL / monthly FUDGE do not. Details in `references/magazines.md`.
- Ank Rouge brand mooks are from 2011–2014, years before the term tenshi-kaiwai was coined (2021). Do not classify them as tenshi-kaiwai publications. Found while checking tenshi-kaiwai print coverage.
- Design-skill trials on one magazine page (eleven skills, parallel versions): editorial + better-typography made the base; visual-hierarchy, color-palette, art-direction, and animation-on-scroll merged in well; ui-ux-pro-max and article-magazine were rejected as not fitting the fashion theme. Conflict rulings that worked are in `references/design.md`.
- Listing-page image order can be offset from product codes. Never trust position alone; verify product code, name, price, or image alt text. Found while recovering 66 missing official images; three wrong images were caught this way.
- Some shops only answer on the `www` host (lunaly.jp fails, www.lunaly.jp works). Try both before declaring a shop down.
- ACRO TOKYO's real domain is acrotokyo.com, not acrotokyo.jp; its product images live on acrotokyo.itembox.cloud, and the `-01.jpg` variant is the main shot. Found while recovering missing images.
- Shopify shops also answer `<product-url>.json` (field `image`, not `featured_image`) and `/collections/<handle>/products.json`, which the Shopify Ajax API page linked below does not document. A collection request returns at most 250 products, so read `&page=2`, `3`… until a page is empty. Checked live 2026-12-25: wego.jp returned 250 on each of pages 1–4; amavel.jp returned 237, then 0.
- One magazine issue can have several covers, and one single several editions. Record the edition with the picture. Found with Zipper autumn 2025 (three covers) and Popteen 2022-06 (regular and no-gift editions); details in `references/cover-images.md`.
- Fujisan answers 200 with a "NO IMAGE" picture when it has no cover, so a download that worked is not proof of a cover. Check the size: all 4 placeholders among 59 pictures were 300 × 409 px. Found on 2026-12-25.

### Official, but easy to miss

- Shopify stores serve product data without a key at `/{locale}/products/{handle}.js`, including `featured_image`. Use it as the normal first choice, before the HTML page. Official: https://shopify.dev/docs/api/ajax/reference/product
- HTTP 429 asks you to slow down, and the response may say how long to wait in `Retry-After`. Wait that long and retry a limited number of times; do not switch to another endpoint of the same shop to keep going. Stop at an explicit refusal (401/403) and mark the item unverified. Official: https://www.rfc-editor.org/rfc/rfc6585.html#section-4
- Apple's iTunes Search API, used for album covers, allows about 20 calls a minute, and its album art must not be used for entertainment value apart from promoting the release. Official: https://performance-partners.apple.com/search-api
