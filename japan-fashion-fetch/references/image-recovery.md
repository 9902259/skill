# Recovering official product images

Goal: for a known product (brand + name, ideally product URL), get the matching official image URL, verified — same item, not a similar one. Methods below recovered 66 missing images in one report (44 marked missing + 22 found in audit), ending at zero missing. Space fetches out (randomised 0.8–2.5s delays per host) to avoid HTTP 429.

## Fast path: the script

`scripts/recover_images.ts` automates the methods below. Input: JSON array of `{brand, name, productUrl?, shopUrl?, brandOnlyShop?}` (at least one URL per item). Output: one JSON object per line, `{brand, name, imageUrl, method, verified, candidates, note}`. It tries palemoba CDN, Shopify product .js, generic page (JSON-LD, og:image, itembox), Shopify collection JSON title match, and BASE shop search, in that order. `verified: true` means the product code or handle came from the item's own URL, or exactly one product has exactly that name and its brand is confirmed; and the image URL returns data that starts as a known image format (the full file is not decoded). Brand is confirmed by the shop's own `vendor` field, or by `brandOnlyShop: true`, which you set only after checking that `shopUrl` sells no other brand. BASE shops give no brand field, so they need it. A product list with a missing or malformed page counts as incomplete. Partial or duplicate names, unconfirmed brands, and images merely found on the page go to `candidates` with `imageUrl: null`. It upgrades known thumbnail patterns and keeps the original when the upgrade does not load. It waits for `Retry-After` on 429/503 (two retries, at most 60s each), stops using a host that refuses access (401/403) or keeps rate-limiting, and gives the reason in `note`. Run it over the whole missing list first, then hand-work only the results that are not `verified` with the manual routes below (find the product page via sitemap/in-shop search/index, ZOZO via Yahoo, Future Shop search, official social, international store same product code). `scripts/measure_images.ts <urls.txt>` audits resolution; only rows with status `ok` are measurements (WebP, AVIF and GIF are reported as unsupported, not as small).

## By platform

- Shopify: `/products/<handle>.js` returns `featured_image` (documented: https://shopify.dev/docs/api/ajax/reference/product); product URL + `.json` returns `image` (undocumented there). If only a collection URL + product name are known, fetch every page of `/collections/<handle>/products.json?limit=250&page=N` until one is empty, and accept only an exact title that occurs once. (Worked for pium, Amavel, DearMyLove, Whinny via wego.jp — find the handle from collection JSON first, e.g. whinnynew/whinny collections, then `/products/<handle>.js`.)
- ACRO TOKYO (acrotokyo.com — not acrotokyo.jp): product-page itembox images on acrotokyo.itembox.cloud; prefer the `-01.jpg` variant. Spaced fetches avoid 429.
- NOEMIE / palemoba.com: product page `palemoba.com/ap/item/i/<CODE>`; official CDN image `itemimg-plm.adss-sys.com/itemimg/PL030/<CODE>/01_001.jpg`. When the shop is down (HTTP 503 maintenance seen 2026-12-14), search-engine-indexed official pages still verify code/title/price/colour.
- BASE shops (fashionstore.jp, thebase.in, official.ec, base.shop — e.g. VOLCAN): use the shop search page, match `<img>` alt text to the item name; images are on the baseec-img-mng host.
- ZOZOTOWN: zozo.jp blocks fetching (403). Use the official ZOZO Yahoo! store instead: `store.shopping.yahoo.co.jp/zozo/<goods-id>.html`, image `z-shopping.c.yimg.jp/.../<goods-id+1,000,000>b_<n>_d_500.jpg` (500px max via this route).
- Future Shop stores (e.g. CANDY STRIPPER): in-shop search `/p/search?keyword=` → product page `/c/<category>/<code>` → og:image (itembox CDN).
- dreamvs.jp (Yumetenbo / DearMyLove): match by exact name + price; of 22 recovered, 21 matched exactly and one same-name listing differed in size range and price — note such differences instead of silently using it.
- Some shops only answer on the `www` host. Try both.

## Verification

- Listing-page image order can be offset from product codes. Never trust position alone; verify product code, name, price, or alt-text match before using an image. (Three wrong REFLEM images in one section were caught and corrected this way.)
- Prefer the official product page / shop / official social original. Never substitute a brand image, similar item, or styling photo. If nothing displayable exists, mark it "official image unavailable".

## Resolution: upgrade thumbnails, know the caps

Measured on 343 unique image URLs in one report: 155 were under 800px wide. Thumbnail patterns that upgrade by URL rewrite:

- palemoba `01_001-72.jpg` → `01_001.jpg` (~1508px)
- Shopify `_150x` suffix: strip it; Shopify `?width=533`: drop the parameter
- runway-webstore `?width=200` → `1200`
- shop-pro `_th.jpg` → `.jpg` (320 → 530px)

Official maxima where no larger variant exists (do not keep hunting): many Shopify uploads cap at 750px; Angelic Pretty `_LL` 600px; makeshop / lilimpark 576px; LIZ LISA fs-storage `-ll` 230px; evelyn `s-` photo 300px (no l-/m- variant); ZOZO via Yahoo 500px. When reporting, separate "upgraded from thumbnail" from "official maximum".
