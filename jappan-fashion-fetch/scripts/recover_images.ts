// recover_images.ts — recover official product image URLs for items whose
// image could not be obtained during a brand check.
// Run with Bun: bun recover_images.ts <items.json>
// Input: JSON array of { brand, name, productUrl?, shopUrl?}
// Output: one JSON object per line:
// { brand, name, imageUrl: string|null, method, verified, note}
"use strict";

interface Item {
brand: string;
name: string;
productUrl?: string;
shopUrl?: string;
}

interface Result {
brand: string;
name: string;
imageUrl: string | null;
method: string;
verified: boolean;
note: string;
}

const UA =
"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36";

function sleepRandom(minMs: number, maxMs: number): Promise<void> {
const ms = minMs + Math.random() * (maxMs - minMs);
return new Promise((resolve) => setTimeout(resolve, ms));
}

async function fetchText(url: string): Promise<string | null> {
try {
const res = await fetch(url, { headers: { "User-Agent": UA}});
if (!res.ok) return null;
return await res.text();
} catch {
return null;
}
}

async function verifyImage(url: string): Promise<boolean> {
try {
const res = await fetch(url, {
headers: { "User-Agent": UA, Range: "bytes=0-1023"},
});
const type = res.headers.get("content-type")?? "";
return (res.status === 200 || res.status === 206) && type.startsWith("image/");
} catch {
return false;
}
}

function decodeEntities(url: string): string {
  return url.replace(/&amp;/g, "&").replace(/&#x3D;/gi, "=").replace(/&quot;/g, '"');
}

// Upgrade thumbnail-pattern URLs to the largest official variant.
function upgradeResolution(url: string): string {
  return url
    .replace(/(_001)-72\.jpg/, "$1.jpg") // palemoba thumbnail
    .replace(/_\d+x\d*\.jpg/, ".jpg") // Shopify _150x size suffix
    .replace(/(itemimg-rcw\.runway-webstore\.net[^ ]*)\?width=\d+/, "$1?width=1200")
    .replace(/(img\d+\.shop-pro\.jp[^ ]*?)_th\.jpg(\?cmsp_timestamp=\d+)?/, "$1.jpg")
    .replace(/([?&])width=533(&?)/, (_m, q: string, amp: string) => (q === "?" && amp ? "?" : ""));
}

function normalize(s: string): string {
return s.replace(/[\s　\[\]（）()]/g, "").toLowerCase();
}

// Method 1: palemoba (NOEMIE / PALEMO shops). Product page
// https://palemoba.com/ap/item/i/<CODE> -> official CDN main image.
function palemobaImage(productUrl: string): string | null {
const m = productUrl.match(/palemoba\.com\/ap\/item\/i\/([A-Za-z0-9]+)/);
if (!m) return null;
return `https://itemimg-plm.adss-sys.com/itemimg/PL030/${m[1]}/01_001.jpg`;
}

// Method 2: Shopify product page -> /products/<handle>.js featured_image.
async function shopifyProductImage(productUrl: string): Promise<string | null> {
const m = productUrl.match(/^(https?:\/\/[^/]+)(?:\/[a-z]{2})?\/products\/([^/?#]+)/);
if (!m) return null;
const text = await fetchText(`${m[1]}/products/${m[2]}.js`);
if (!text) return null;
try {
const data = JSON.parse(text) as { featured_image?: string; images?: string[]};
const img = data.featured_image?? data.images?.[0];
if (!img) return null;
return img.startsWith("//")? `https:${img}`: img;
} catch {
return null;
}
}

// Method 3: Shopify collection + item name -> products.json title match.
async function shopifyCollectionImage(
collectionUrl: string,
name: string,
): Promise<string | null> {
const m = collectionUrl.match(/^(https?:\/\/[^/]+(?:\/[a-z]{2})?\/collections\/[^/?#]+)/);
if (!m) return null;
const text = await fetchText(`${m[1]}/products.json?limit=250`);
if (!text) return null;
try {
const data = JSON.parse(text) as {
products?: { title: string; images?: { src: string}[]}[];
};
const target = normalize(name);
const hit = data.products?.find((p) => normalize(p.title).includes(target) || target.includes(normalize(p.title)));
return hit?.images?.[0]?.src?? null;
} catch {
return null;
}
}

// Method 4: BASE shops (fashionstore.jp, thebase.in, official.ec, base.shop).
// Shop search page, match <img> alt against the item name.
async function baseSearchImage(shopUrl: string, name: string): Promise<string | null> {
const origin = new URL(shopUrl).origin;
const html = await fetchText(`${origin}/search?q=${encodeURIComponent(name)}`);
if (!html) return null;
const target = normalize(name);
const imgRe = /<img[^>]+src="([^"]+)"[^>]*alt="([^"]*)"|<img[^>]+alt="([^"]*)"[^>]*src="([^"]+)"/g;
let m: RegExpExecArray | null;
while ((m = imgRe.exec(html))!== null) {
const src = m[1]?? m[4];
const alt = m[2]?? m[3]?? "";
if (src && src.includes("baseec-img") && normalize(alt).includes(target)) {
return src.startsWith("//")? `https:${src}`: src;
}
}
return null;
}

// Method 5: generic official product page — og:image, JSON-LD, then known
// image-CDN patterns in the HTML (ACRO itembox prefers the -01 main image).
async function genericPageImage(productUrl: string): Promise<string | null> {
const html = await fetchText(productUrl);
if (!html) return null;

const og = html.match(/<meta[^>]+property="og:image"[^>]+content="([^"]+)"/);
if (og) return og[1];

const ld = html.match(/"image"\s*:\s*"(https?:[^"]+)"/);
if (ld) return ld[1];

const itembox = [...html.matchAll(/https:\/\/[a-z0-9.-]*itembox\.cloud\/[^"'\s]+/g)].map((x) => x[0]);
const main = itembox.find((u) => /-01\.(jpe?g|png|webp)/.test(u))?? itembox[0];
if (main) return main;

const cdn = html.match(/https:\/\/(?:baseec-img[^"'\s]+|itemimg[^"'\s]+)/);
if (cdn) return cdn[0];

return null;
}

async function recover(item: Item): Promise<Result> {
const attempts: { method: string; run: () => Promise<string | null>}[] = [];

if (item.productUrl) {
const url = item.productUrl;
attempts.push({ method: "palemoba-cdn", run: async () => palemobaImage(url)});
attempts.push({ method: "shopify-product-js", run: () => shopifyProductImage(url)});
attempts.push({ method: "shopify-collection-json", run: () => shopifyCollectionImage(url, item.name)});
attempts.push({ method: "generic-page", run: () => genericPageImage(url)});
}
if (item.shopUrl) {
const shop = item.shopUrl;
attempts.push({ method: "base-search", run: () => baseSearchImage(shop, item.name)});
attempts.push({ method: "shopify-collection-json", run: () => shopifyCollectionImage(shop, item.name)});
}

for (const attempt of attempts) {
const raw = await attempt.run();
    const candidate = raw ? upgradeResolution(decodeEntities(raw)) : null;
await sleepRandom(800, 2500);
if (!candidate) continue;
const verified = await verifyImage(candidate);
if (verified) {
return { brand: item.brand, name: item.name, imageUrl: candidate, method: attempt.method, verified, note: ""};
}
}
return {
brand: item.brand,
name: item.name,
imageUrl: null,
method: "none",
verified: false,
note: "official image unavailable",
};
}

const inputPath = process.argv[2];
if (!inputPath) {
console.error("Usage: bun recover_images.ts <items.json>");
process.exit(1);
}

const items = JSON.parse(await Bun.file(inputPath).text()) as Item[];
for (const item of items) {
const result = await recover(item);
console.log(JSON.stringify(result));
}
