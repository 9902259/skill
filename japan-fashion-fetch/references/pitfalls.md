# Experience summary and error-prone points

From two full tracking runs (23 brands, then 78 brands: 356 new/pre-order items, 36 brands with new items, 22 determinable bestsellers) and building the magazine report page, November–December 2026.

## Fetching fast

- Split brands into parallel batches (six batches of ~13 worked) and fetch shops concurrently; a sequential 78-brand run is the slow path. Keep per-host spacing randomised (0.8–2.5s) — parallelism across hosts, politeness within one host.
- Prefer machine-readable feeds over HTML: Shopify `/collections/<handle>/products.json?limit=250&page=N` returns up to 250 products per request (names, prices, images, handles), so read pages until one is empty; `/products/<handle>.js` per item; shop `sitemap.xml` enumerates product URLs on JS-heavy stores. HTML scraping is the fallback, not the default.
- Capture baselines as data (JSON keyed by product code/URL), not prose. Diffing prose lists by eye is where items get missed or double-counted.
- For images, run `scripts/recover_images.ts` first (batch input JSON, one JSON line out per item, thumbnail upgrade built in), then hand-work everything not `verified`. In the reference run an earlier version matched manual recovery on REFLEM / Whinny / NOEMIE / VOLCAN test items. `scripts/measure_images.ts <urls.txt>` prints pixel sizes via range fetch + header parse, so low-res auditing reads at most 256 KB per image.
- Both scripts run with Bun (`bun scripts/recover_images.ts items.json`); any runtime with fetch and TypeScript stripping, or a plain port, works — the methods matter, not the runtime.

## Errors actually made, and the guard for each

- **Restock reported as new products.** Two evelyn news posts were restock announcements (sainyuuka); an early pass listed 24 "new" items that were not. Guard: read the news headline type before counting; restock, re-order, and made-to-order re-runs are not new releases. DimMoire made-to-order re-orders are the same trap.
- **Wrong images from listing order.** Listing-page image order can be offset from product codes; three REFLEM images landed on the wrong items. Guard: verify code/name/price/alt per image, never position.
- **Thumbnail used as the image.** 155 of 343 image URLs in one report were under 800px, many of them 72–320px thumbnails with a larger official variant one URL rewrite away. Guard: apply the upgrade patterns in `image-recovery.md`, then measure; report "upgraded" vs "official maximum" separately.
- **Guessed domain.** ACRO TOKYO is acrotokyo.com, not acrotokyo.jp. Guard: take domains from the brand's own links/social profile, not from the brand name.
- **Same storefront, different brands — and the reverse.** MA*RS and Princess Melody share lilimpark.jp but are separate brands; DearMyLove and Yumetenbo are one company and one entry. Guard: confirm company identity, not storefront identity.
- **JS-loaded rankings treated as absent.** LIZ LISA and ROJITA bestseller rankings load via JS and were unverifiable from fetched HTML. Guard: mark unverifiable as unverifiable; do not downgrade to a guessed bestseller, and do not claim the ranking does not exist.
- **Shop down treated as no products.** palemoba.com returned HTTP 503 (maintenance) during image recovery; NOEMIE items were still verifiable via search-indexed official pages + CDN pattern. Guard: a failed fetch proves nothing about the catalogue.
- **Trial-reading claim from index data.** One research pass said LARME 065 had a BookLive trial; live check showed trial reading greyed out for LARME. Guard: availability claims need the live page, not a search snippet.
- **Counts drifting.** Repeated names (15 in one 239-item catalogue), colour variants as separate product pages (13 pages = 8 designs at MA*RS), and merged brands all change totals. Guard: state the counting unit (designs vs pages vs variants) and re-derive totals from the list before reporting.
- **Pre-orders dropped after one report.** Guard: pre-order/COMING SOON items persist in every report until actually on sale.
- **Bestseller invented from buzz.** Only 22 of 78 brands had a determinable official No. 1. Guard: the three-step rule (sales figures → official ranking → cannot determine); social heat is not evidence.
- **Unverifiable brands silently skipped.** In the 78-brand run, mammal, CIVARIZE, nyan Me, Hauls, XU TOKYO, IOT TOKYO (shop 404), jiljil, lilLilly, HEIHEI, and yuenii could not be fully verified. Guard: list them as gaps in the method note; baselines fix the undated ones next run.
- **Design: dashboard creep.** Stats blocks, search/filter toolbars, and editor's-memo boxes each made the page stop feeling like a magazine and were removed. Guard: if it would not appear in print, it needs a strong reason to appear on the page.
- **Design: per-item dots.** 33 rail dots wrapped to two rows. Guard: dots per page of visible width, capped ~9, active = elongated capsule.
- **Design: floating-element off-by-one.** Themed elements must key to the page being entered, not the page being left.
- **Automated screenshots unavailable.** The build sandbox could not launch a browser (missing bubblewrap), so visual verification silently did not happen across many rounds. Guard: say plainly when a page was source-reviewed but not visually verified; never imply a screenshot check passed.

## Supplements worth adding next run

- Full baselines still missing for NOEMIE and Honey Cinnamon; TRAVAS TOKYO baseline not established (official shop unreachable; a ZOZOTOWN list exists but must not be used as the baseline). Retry the official shop first.
- Several brands publish no product intro text, only material/size tables — description writing needs the type/feature fallback, rewritten magazine-style, not templated.
- A few remote images could not be localised (Rakuten CDN and similar); hotlinking official CDNs is the fallback, with the resolution caps in `image-recovery.md`.
- Magazine style references split by sub-style (LARME for jirai, early LARME for ryousangata, KERA for gothic punk, Gothic & Lolita Bible for lolita, none found for mizuiro/tenshi as of 2026-11-27) — pick the reference per section, not one magazine for the whole page.
