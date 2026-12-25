// recover_images.ts — recover official product image URLs for items whose
// image could not be obtained during a brand check.
// Run with Bun: bun recover_images.ts <items.json>
// Input: JSON array of { brand, name, productUrl?, shopUrl?, brandOnlyShop? }
//        (URLs may omit https://, as in references/brands.md)
// Set brandOnlyShop: true only after checking that shopUrl sells nothing but
// this brand. Otherwise a name match needs the shop's own vendor field.
// Output: one JSON object per item, one per line:
//   { brand, name, imageUrl, method, verified, candidates, note }
// imageUrl is set only when the image is tied to that exact product (product
// code/handle, or an exact and unique name of the same brand) and its first
// bytes are a known image format; the full file is not decoded. Anything
// weaker is listed in candidates for a manual check, with imageUrl null.
import { readFileSync, realpathSync } from "node:fs";
import { imageFormat, readUpTo } from "./measure_images.ts";

export interface Item {
  brand: string;
  name: string;
  productUrl?: string;
  shopUrl?: string;
  brandOnlyShop?: boolean;
}

export interface Result {
  brand: string;
  name: string;
  imageUrl: string | null;
  method: string;
  verified: boolean;
  candidates: string[];
  note: string;
}

interface Found {
  exact: string | null;
  candidates: string[];
  note?: string;
}

export const config = {
  minDelayMs: 800,
  maxDelayMs: 2500,
  backoffMs: 5000,
  maxRetries: 2,
  // A shop asking for a longer wait than this is left for a later run.
  maxRetryAfterMs: 60_000,
  timeoutMs: 30_000,
  maxPages: 40,
};

const UA =
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36";
const PAGE_SIZE = 250;
const NOTHING: Found = { exact: null, candidates: [] };

const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

// Hosts that refused access or kept rate-limiting: no more requests this run.
const stoppedHosts = new Map<string, string>();
const nextRequestAt = new Map<string, number>();
const collections = new Map<string, Promise<Product[]>>();

export function resetState(): void {
  stoppedHosts.clear();
  nextRequestAt.clear();
  collections.clear();
}

export function retryAfterMs(value: string | null): number | null {
  if (!value) return null;
  if (/^\d+$/.test(value.trim())) return Number(value) * 1000;
  const date = Date.parse(value);
  return Number.isNaN(date) ? null : Math.max(0, date - Date.now());
}

// Fetch with per-host spacing. Throws an Error whose message is the reason.
async function politeFetch(url: string, headers: Record<string, string> = {}): Promise<Response> {
  const host = new URL(url).host;
  for (let attempt = 0; ; attempt++) {
    const stopped = stoppedHosts.get(host);
    if (stopped) throw new Error(`${host}: ${stopped}`);

    const wait = (nextRequestAt.get(host) ?? 0) - Date.now();
    if (wait > 0) await sleep(wait);
    let res: Response;
    try {
      res = await fetch(url, {
        headers: { "User-Agent": UA, ...headers },
        signal: AbortSignal.timeout(config.timeoutMs),
      });
    } catch (e) {
      throw new Error(`${host}: request failed (${(e as Error).message})`);
    } finally {
      const gap = config.minDelayMs + Math.random() * (config.maxDelayMs - config.minDelayMs);
      nextRequestAt.set(host, Date.now() + gap);
    }
    if (res.ok) return res;
    await res.body?.cancel();

    if (res.status === 401 || res.status === 403 || res.status === 451) {
      stoppedHosts.set(host, `access refused (HTTP ${res.status})`);
    } else if (res.status === 429 || res.status === 503) {
      const pause = retryAfterMs(res.headers.get("retry-after")) ?? config.backoffMs * 2 ** attempt;
      if (attempt >= config.maxRetries || pause > config.maxRetryAfterMs) {
        stoppedHosts.set(host, `rate-limited or unavailable (HTTP ${res.status}), try later`);
      } else {
        nextRequestAt.set(host, Date.now() + pause);
      }
    } else {
      throw new Error(`${host}: HTTP ${res.status}`);
    }
  }
}

async function isLiveImage(url: string): Promise<boolean> {
  const res = await politeFetch(url, { Range: "bytes=0-1023" });
  return imageFormat(await readUpTo(res, 1024)) !== null;
}

function decodeEntities(s: string): string {
  return s
    .replace(/&#x3D;/gi, "=")
    .replace(/&quot;/g, '"')
    .replace(/&#0?39;/g, "'")
    .replace(/&amp;/g, "&");
}

export function withScheme(url: string): string {
  const trimmed = url.trim();
  return /^https?:\/\//i.test(trimmed) ? trimmed : `https://${trimmed}`;
}

// Upgrade thumbnail-pattern URLs to the largest official variant.
export function upgradeResolution(url: string): string {
  const upgraded = url
    .replace(/(_001)-72\.jpg/, "$1.jpg") // palemoba thumbnail
    .replace(/_\d+x\d*\.jpg/, ".jpg") // Shopify _150x size suffix
    .replace(/(itemimg-rcw\.runway-webstore\.net[^ ]*)\?width=\d+/, "$1?width=1200")
    .replace(/(img\d+\.shop-pro\.jp[^ ]*?)_th\.jpg(\?cmsp_timestamp=\d+)?/, "$1.jpg");
  const parsed = new URL(upgraded);
  if (parsed.searchParams.get("width") !== "533") return upgraded;
  parsed.searchParams.delete("width"); // Shopify ?width=533
  return parsed.href;
}

export function normalize(s: string): string {
  return decodeEntities(s).normalize("NFKC").replace(/[\s[\]()]/g, "").toLowerCase();
}

// Same product only when exactly one entry has exactly this name. Partial
// matches ("Sample Dress" / "Sample Dress Long") are candidates, never a match.
export function matchByName(entries: { name: string; image: string }[], name: string): Found {
  const target = normalize(name);
  if (!target) return NOTHING;
  const exact = entries.filter((e) => normalize(e.name) === target);
  if (exact.length === 1) return { exact: exact[0].image, candidates: [] };
  const near = exact.length
    ? exact
    : entries.filter((e) => {
        const n = normalize(e.name);
        return n && (n.includes(target) || target.includes(n));
      });
  return { exact: null, candidates: near.map((e) => e.image) };
}

// "MA*RS (マーズ), also written amoebamars / X" -> each of the names.
export function sameBrand(vendor: string | undefined, brand: string): boolean {
  const v = normalize(vendor ?? "");
  return v !== "" && [brand, ...brand.split(/[()（）\/,、]|also written/)].some((b) => normalize(b) === v);
}

// A unique name in a shop is not enough when the shop may carry other brands.
function requireBrand(found: Found, confirmed: boolean): Found {
  if (!found.exact || confirmed) return found;
  return { exact: null, candidates: [found.exact], note: "exact name found, brand not confirmed" };
}

// Method 1: palemoba (NOEMIE / PALEMO shops). Product page
// https://palemoba.com/ap/item/i/<CODE> -> official CDN main image.
export function palemobaImage(productUrl: string): Found {
  const m = productUrl.match(/palemoba\.com\/ap\/item\/i\/([A-Za-z0-9]+)/);
  if (!m) return NOTHING;
  return { exact: `https://itemimg-plm.adss-sys.com/itemimg/PL030/${m[1]}/01_001.jpg`, candidates: [] };
}

const LOCALE = "(?:\\/[a-z]{2}(?:-[a-z]{2})?)?";

// Method 2: Shopify product page -> /{locale}/products/<handle>.js. Also
// accepts the /collections/<c>/products/<handle> form that listings link to.
export function shopifyProductJsUrl(productUrl: string): string | null {
  const m = productUrl.match(
    new RegExp(`^(https?:\\/\\/[^/]+${LOCALE})(?:\\/collections\\/[^/?#]+)?\\/products\\/([^/?#]+)`, "i"),
  );
  return m ? `${m[1]}/products/${m[2].replace(/\.(js|json)$/, "")}.js` : null;
}

async function shopifyProductImage(productUrl: string): Promise<Found> {
  const url = shopifyProductJsUrl(productUrl);
  if (!url) return NOTHING;
  const data = (await (await politeFetch(url)).json()) as { featured_image?: string; images?: string[] };
  const img = data.featured_image ?? data.images?.[0];
  return { exact: img ? new URL(img, url).href : null, candidates: [] };
}

interface Product {
  title: string;
  vendor?: string;
  images?: { src: string }[];
}

// products.json returns at most 250 products per page: read until a page is
// empty. An incomplete or malformed read throws, because a unique name
// cannot be shown.
async function readCollection(base: string): Promise<Product[]> {
  const all: Product[] = [];
  for (let page = 1; page <= config.maxPages; page++) {
    const res = await politeFetch(`${base}/products.json?limit=${PAGE_SIZE}&page=${page}`);
    const products = ((await res.json()) as { products?: Product[] } | null)?.products;
    if (!Array.isArray(products) || products.some((p) => typeof p?.title !== "string")) {
      throw new Error(`${base}: page ${page} is not a product list, not fully read`);
    }
    if (products.length === 0) return all;
    all.push(...products);
  }
  throw new Error(`${base}: more than ${config.maxPages} pages, not fully read`);
}

// Method 3: Shopify collection + item name -> products.json title match.
async function shopifyCollectionImage(collectionUrl: string, { brand, name }: Item, brandOnly: boolean): Promise<Found> {
  const m = collectionUrl.match(new RegExp(`^https?:\\/\\/[^/]+${LOCALE}\\/collections\\/[^/?#]+`, "i"));
  if (!m) return NOTHING;
  if (!collections.has(m[0])) collections.set(m[0], readCollection(m[0]));
  const products = await collections.get(m[0])!;
  // Keep products without an image: they still make a name ambiguous.
  const found = matchByName(products.map((p) => ({ name: p.title, image: p.images?.[0]?.src ?? "" })), name);
  const match = products.find((p) => normalize(p.title) === normalize(name));
  return requireBrand(
    { exact: found.exact || null, candidates: found.candidates.filter(Boolean) },
    brandOnly || sameBrand(match?.vendor, brand),
  );
}

function attribute(tag: string, name: string): string | null {
  const m = tag.match(new RegExp(`\\s${name}\\s*=\\s*(?:"([^"]*)"|'([^']*)')`, "i"));
  return m ? decodeEntities(m[1] ?? m[2]) : null;
}

// Method 4: BASE shops (fashionstore.jp, thebase.in, official.ec, base.shop).
// Shop search page, match <img> alt against the item name.
async function baseSearchImage(shopUrl: string, name: string, brandOnly: boolean): Promise<Found> {
  const url = new URL(shopUrl);
  if (!/(^|\.)(fashionstore\.jp|thebase\.in|official\.ec|base\.shop|theshop\.jp)$/.test(url.hostname)) return NOTHING;
  const html = await (await politeFetch(`${url.origin}/search?q=${encodeURIComponent(name)}`)).text();
  const entries = new Map<string, { name: string; image: string }>();
  for (const [tag] of html.matchAll(/<img\b[^>]*>/gi)) {
    const src = attribute(tag, "src");
    const alt = attribute(tag, "alt");
    if (src?.includes("baseec-img") && alt) {
      const image = new URL(src, url.origin).href;
      entries.set(image, { name: alt, image });
    }
  }
  return requireBrand(matchByName([...entries.values()], name), brandOnly);
}

function findProducts(node: unknown): Record<string, unknown>[] {
  if (Array.isArray(node)) return node.flatMap(findProducts);
  if (!node || typeof node !== "object") return [];
  const obj = node as Record<string, unknown>;
  const isProduct = [obj["@type"]].flat().includes("Product");
  return [...(isProduct ? [obj] : []), ...findProducts(obj["@graph"])];
}

// Method 5: generic official product page. JSON-LD and og:image count as exact
// only when the page names this product; CDN images found in the HTML may
// belong to a related item, so they are always candidates.
export function parseProductPage(html: string, pageUrl: string, name: string): Found {
  const target = normalize(name);
  const abs = (u: string) => new URL(decodeEntities(u), pageUrl).href;
  const candidates: string[] = [];
  const named: { id: string; image: string }[] = [];

  for (const [, json] of html.matchAll(/<script[^>]+application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi)) {
    let products: Record<string, unknown>[] = [];
    try {
      products = findProducts(JSON.parse(json));
    } catch {
      continue;
    }
    for (const p of products) {
      const first = [p.image].flat()[0] as string | { url?: string } | undefined;
      const src = typeof first === "string" ? first : first?.url;
      // Keep same-named products without an image: they make the name ambiguous.
      if (target && normalize(String(p.name ?? "")) === target) {
        const id = p.sku ?? p.productID ?? p.url ?? p["@id"];
        named.push({ id: id ? String(id) : "", image: src ? abs(src) : "" });
      } else if (src) candidates.push(abs(src));
    }
  }
  if (named.length) {
    // Repeated markup for one product is fine: the same code/URL throughout,
    // or, where a code is missing, the same image and no conflicting codes.
    const images = [...new Set(named.map((n) => n.image).filter(Boolean))];
    const ids = new Set(named.map((n) => n.id).filter(Boolean));
    const sameId = ids.size === 1 && named.every((n) => n.id);
    const sameImage = ids.size <= 1 && images.length === 1 && named.every((n) => n.image);
    if (named.length > 1 && !sameId && !sameImage) {
      return { exact: null, candidates: images, note: "several products on the page have this name" };
    }
    if (images.length) return { exact: images[0], candidates: [] };
  }

  const metas = [...html.matchAll(/<meta\b[^>]*>/gi)].map(([tag]) => tag);
  const og = (p: string) => {
    const tag = metas.find((t) => attribute(t, "property") === p);
    return tag ? attribute(tag, "content") : null;
  };
  const image = og("og:image");
  if (image) {
    const titles = [og("og:title") ?? "", html.match(/<title[^>]*>([^<]*)/i)?.[1] ?? ""];
    // "Name | Shop", "Name - Shop": one whole part has to equal the name.
    const parts = titles.flatMap((t) => [t, ...t.split(/\s*[|｜:：]\s*|\s+[-–—]\s+/)]);
    if (target && parts.some((p) => normalize(p) === target)) return { exact: abs(image), candidates: [] };
    candidates.push(abs(image));
  }

  const cdn = [
    ...html.matchAll(/https:\/\/(?:[a-z0-9.-]*itembox\.cloud\/|baseec-img|itemimg)[^"'\s<>\\)]+/g),
  ].map(([u]) => abs(u));
  // ACRO itembox: the -01 variant is the main shot.
  cdn.sort((a, b) => Number(/-01\.(jpe?g|png|webp)/.test(b)) - Number(/-01\.(jpe?g|png|webp)/.test(a)));
  candidates.push(...cdn.slice(0, 5));
  return { exact: null, candidates };
}

async function genericPageImage(productUrl: string, name: string): Promise<Found> {
  const html = await (await politeFetch(productUrl)).text();
  return parseProductPage(html, productUrl, name);
}

export async function recover(item: Item): Promise<Result> {
  const attempts: { method: string; run: () => Found | Promise<Found> }[] = [];
  if (item.productUrl) {
    const url = withScheme(item.productUrl);
    attempts.push({ method: "palemoba-cdn", run: () => palemobaImage(url) });
    attempts.push({ method: "shopify-product-js", run: () => shopifyProductImage(url) });
    attempts.push({ method: "generic-page", run: () => genericPageImage(url, item.name) });
    attempts.push({ method: "shopify-collection-json", run: () => shopifyCollectionImage(url, item, false) });
  }
  if (item.shopUrl) {
    const shop = withScheme(item.shopUrl);
    attempts.push({ method: "base-search", run: () => baseSearchImage(shop, item.name, item.brandOnlyShop === true) });
    attempts.push({ method: "shopify-collection-json", run: () => shopifyCollectionImage(shop, item, item.brandOnlyShop === true) });
  }

  const candidates = new Set<string>();
  const problems = new Set<string>();
  for (const { method, run } of attempts) {
    try {
      const found = await run();
      for (const c of found.candidates) candidates.add(c);
      if (found.note) problems.add(found.note);
      if (!found.exact) continue;
      // Fall back to the original when the upgraded URL does not exist.
      for (const url of new Set([upgradeResolution(found.exact), found.exact])) {
        try {
          if (await isLiveImage(url)) {
            return { brand: item.brand, name: item.name, imageUrl: url, method, verified: true, candidates: [], note: "" };
          }
          problems.add(`${url}: not an image`);
        } catch (e) {
          problems.add((e as Error).message);
        }
      }
      // Right product, image not loadable here: keep it for a manual check.
      candidates.add(found.exact);
    } catch (e) {
      problems.add((e as Error).message);
    }
  }
  const summary = candidates.size
    ? "no exact match confirmed; check candidates by hand"
    : problems.size
      ? "not determined: a check failed"
      : "official image not found";
  return {
    brand: item.brand,
    name: item.name,
    imageUrl: null,
    method: "none",
    verified: false,
    candidates: [...candidates],
    note: [summary, ...problems].join("; "),
  };
}

if (process.argv[1] && realpathSync(process.argv[1]) === import.meta.filename) {
  const inputPath = process.argv[2];
  if (!inputPath) {
    console.error("Usage: bun recover_images.ts <items.json>");
    process.exit(1);
  }
  for (const item of JSON.parse(readFileSync(inputPath, "utf8")) as Item[]) {
    console.log(JSON.stringify(await recover(item)));
  }
}
