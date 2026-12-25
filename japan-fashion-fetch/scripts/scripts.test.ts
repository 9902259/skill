// Offline tests against a local mock shop. Run: bun test scripts/
import { afterAll, beforeAll, beforeEach, expect, test } from "bun:test";
import { MAX_BYTES, measureAll, parseSize, type Measurement } from "./measure_images";
import {
  config, matchByName, palemobaImage, parseProductPage, recover, resetState,
  retryAfterMs, sameBrand, shopifyProductJsUrl, upgradeResolution, withScheme,
} from "./recover_images";

let server: ReturnType<typeof Bun.serve>;
let base = "";
let hits: string[] = [];
let sent = 0;
// Minimal JPEG header, 2x3 pixels.
const JPEG = new Uint8Array([0xff, 0xd8, 0xff, 0xc0, 0, 11, 8, 0, 3, 0, 2, 1, 1, 0x11, 0, 0xff, 0xd9]);
const image = (name: string) => ({ src: `${base}/img/${name}.jpg` });
const count = (path: string) => hits.filter((h) => h.startsWith(path)).length;

beforeAll(() => {
  Object.assign(config, { minDelayMs: 0, maxDelayMs: 0, backoffMs: 1 });
  server = Bun.serve({
    port: 0,
    fetch(req) {
      const { pathname: p, searchParams: q } = new URL(req.url);
      hits.push(p);
      if (p === "/products/sample-dress.js") return Response.json({ featured_image: "/img/right.jpg" });
      if (p === "/products/thumb.js") return Response.json({ featured_image: "/img/only_150x.jpg" });
      if (p === "/img/only.jpg") return new Response("", { status: 404 });
      if (p.startsWith("/collections/all/")) {
        const page = Number(q.get("page"));
        if (page === 1)
          return Response.json({ products: Array.from({ length: 250 }, (_, i) => ({ title: `Filler ${i}`, images: [image("f")] })) });
        if (page === 2)
          return Response.json({ products: [
            { title: "Sample Dress Long", images: [image("long")] },
            { title: "Sample Dress", vendor: "A", images: [image("right")] },
            { title: "Twin", images: [image("t1")] }, { title: "Twin", images: [image("t2")] },
          ] });
        return Response.json({ products: [] });
      }
      if (p === "/limited" && count("/limited") === 1) return new Response("", { status: 429, headers: { "retry-after": "0" } });
      if (p === "/limited") return new Response(`<title>Coat | Shop</title><meta content="/img/coat.jpg" property="og:image">`);
      if (p === "/long-wait") return new Response("", { status: 429, headers: { "retry-after": "3600" } });
      if (p.startsWith("/denied")) return new Response("", { status: 403 });
      if (p === "/big.png") {
        const chunk = new Uint8Array(65_536);
        chunk.set([0x89, 0x50, 0x4e, 0x47, 13, 10, 26, 10, 0, 0, 0, 13, 73, 72, 68, 82, 0, 0, 3, 32, 0, 0, 4, 176]);
        return new Response(new ReadableStream({
          async pull(c) { sent += chunk.length; c.enqueue(chunk); if (sent >= 50_000_000) c.close(); await Bun.sleep(1); },
        }));
      }
      if (p.startsWith("/collections/broken/")) {
        return Response.json(q.get("page") === "1"
          ? { products: [{ title: "Sample Dress", vendor: "A", images: [image("right")] }] }
          : { message: "temporarily unavailable" });
      }
      if (p === "/products/mislabeled.js") return Response.json({ featured_image: "/img/text.jpg" });
      if (p === "/img/text.jpg") return new Response("not an image", { headers: { "content-type": "image/jpeg" } });
      if (p.startsWith("/img/")) return new Response(JPEG, { headers: { "content-type": "image/jpeg" } });
      return new Response("", { status: 404 });
    },
  });
  base = `http://localhost:${server.port}`;
});
afterAll(() => server.stop(true));
beforeEach(() => { hits = []; resetState(); });

test("collection-style product URL uses the exact handle", async () => {
  const r = await recover({ brand: "A", name: "Sample Dress", productUrl: `${base}/collections/all/products/sample-dress` });
  expect(r).toMatchObject({ imageUrl: `${base}/img/right.jpg`, method: "shopify-product-js", verified: true });
  expect(shopifyProductJsUrl("https://s.example/en-us/products/a?x=1")).toBe("https://s.example/en-us/products/a.js");
});

test("collection match reads page 2 and ignores substring titles", async () => {
  const r = await recover({ brand: "A", name: "Sample Dress", shopUrl: `${base}/collections/all` });
  expect(r).toMatchObject({ imageUrl: `${base}/img/right.jpg`, verified: true });
});

test("duplicate and partial names are unverified candidates", async () => {
  const twin = await recover({ brand: "A", name: "Twin", shopUrl: `${base}/collections/all` });
  expect(twin).toMatchObject({ imageUrl: null, verified: false });
  expect(twin.candidates).toHaveLength(2);
  expect(matchByName([{ name: "Sample Dress Long", image: "x" }], "Sample Dress")).toEqual({ exact: null, candidates: ["x"] });
});

test("missing scheme or malformed URL still gives a result", async () => {
  expect(withScheme("volcan.fashionstore.jp")).toBe("https://volcan.fashionstore.jp");
  const r = await recover({ brand: "A", name: "X", shopUrl: "http://[bad" });
  expect(r).toMatchObject({ imageUrl: null, verified: false });
  expect(r.note).toContain("not determined");
});

test("width=533 is removed cleanly in any position", () => {
  const u = "https://cdn.example/a.jpg";
  expect(upgradeResolution(`${u}?v=7&width=533&format=webp`)).toBe(`${u}?v=7&format=webp`);
  expect(upgradeResolution(`${u}?width=533&v=7`)).toBe(`${u}?v=7`);
  expect(upgradeResolution(`${u}?v=7&width=533`)).toBe(`${u}?v=7`);
  expect(upgradeResolution(`${u}?width=533`)).toBe(u);
  expect(upgradeResolution(`${u}?width=5330`)).toBe(`${u}?width=5330`);
});

test("falls back to the original when the upgraded URL is missing", async () => {
  const r = await recover({ brand: "A", name: "Thumb", productUrl: `${base}/products/thumb` });
  expect(r).toMatchObject({ imageUrl: `${base}/img/only_150x.jpg`, verified: true });
});

test("Retry-After is honoured, long waits and refusals stop the host", async () => {
  expect(retryAfterMs("2")).toBe(2000);
  expect(await recover({ brand: "A", name: "Coat", productUrl: `${base}/limited` })).toMatchObject({ verified: true });
  const slow = await recover({ brand: "A", name: "Coat", productUrl: `${base}/long-wait` });
  expect(slow.note).toContain("HTTP 429");
  expect(count("/long-wait")).toBe(1);
  resetState();
  hits = [];
  const denied = await recover({ brand: "A", name: "Coat", productUrl: `${base}/denied`, shopUrl: `${base}/collections/all` });
  expect(denied.note).toContain("access refused (HTTP 403)");
  expect(hits).toEqual(["/denied"]);
});

test("a page image counts only when the page names the product", () => {
  const og = (t: string) => `<title>${t}</title><meta property="og:image" content="https://cdn.example/a.jpg">`;
  const parse = (html: string) => parseProductPage(html, "https://s.example/p", "Sample Dress");
  expect(parse(og("Sample Dress | Shop")).exact).toBe("https://cdn.example/a.jpg");
  expect(parse(og("Sample Dress Long | Shop"))).toEqual({ exact: null, candidates: ["https://cdn.example/a.jpg"] });
  const ld = `<script type="application/ld+json">{"@graph":[{"@type":"Product","name":"Sample Dress","image":["https:\\/\\/cdn.example\\/b.jpg"]}]}</script>`;
  expect(parse(ld).exact).toBe("https://cdn.example/b.jpg");
  expect(palemobaImage("https://palemoba.com/ap/item/i/ABC1").exact).toContain("/ABC1/01_001.jpg");
});

test("measuring stops early when a server ignores Range, and names failures", async () => {
  const out: Measurement[] = [];
  await measureAll([`${base}/big.png`, `${base}/denied/1`, `${base}/denied/2`], (m) => out.push(m));
  expect(out[0]).toMatchObject({ width: 800, height: 1200, status: "ok" });
  expect(sent).toBeLessThan(MAX_BYTES * 20);
  expect(out.map((m) => m.status).slice(1)).toEqual(["HTTP 403", "skipped after HTTP 403"]);
  expect(parseSize(new TextEncoder().encode("RIFF0000WEBP")).status).toBe("unsupported format: webp");
});

test("same name on two products is ambiguous, also across scripts", () => {
  const ld = (o: object) => `<script type="application/ld+json">${JSON.stringify({ "@type": "Product", name: "Sample Dress", ...o })}</script>`;
  const og = `<title>Sample Dress</title><meta property="og:image" content="https://cdn.example/og.jpg">`;
  const a = "https://cdn.example/a.jpg";
  const b = "https://cdn.example/b.jpg";
  const parse = (html: string) => parseProductPage(og + html, "https://s.example/p", "Sample Dress");
  expect(parse(ld({ sku: "1", image: a }) + ld({ sku: "2", image: b }))).toMatchObject({ exact: null, candidates: [a, b] });
  expect(parse(ld({ image: a }) + ld({ image: b })).exact).toBeNull();
  expect(parse(ld({ sku: "1", image: a }) + ld({ sku: "1", image: b })).exact).toBe(a);
  // A second product without an image, or with a shared image, is still a second product.
  expect(parse(ld({ sku: "1", image: a }) + ld({ sku: "2" }))).toMatchObject({ exact: null, candidates: [a] });
  expect(parse(ld({ sku: "2" }) + ld({ sku: "1", image: a })).exact).toBeNull();
  expect(parse(ld({ sku: "1", image: a }) + ld({ sku: "2", image: a })).exact).toBeNull();
  expect(parse(ld({ image: a }) + ld({ image: a })).exact).toBe(a);
  expect(parse(ld({ sku: "1" })).exact).toBe("https://cdn.example/og.jpg");
});

test("a malformed later page means incomplete, not the end", async () => {
  const r = await recover({ brand: "A", name: "Sample Dress", shopUrl: `${base}/collections/broken` });
  expect(r).toMatchObject({ imageUrl: null, verified: false });
  expect(r.note).toContain("page 2 is not a product list");
});

test("a name match needs brand evidence", async () => {
  const item = { brand: "Other", name: "Sample Dress", shopUrl: `${base}/collections/all` };
  const r = await recover(item);
  expect(r).toMatchObject({ imageUrl: null, verified: false, candidates: [`${base}/img/right.jpg`] });
  expect(r.note).toContain("brand not confirmed");
  expect(await recover({ ...item, brandOnlyShop: true })).toMatchObject({ verified: true });
  expect(sameBrand("MA*RS", "MA*RS (マーズ)")).toBe(true);
  expect(sameBrand("Princess Melody", "MA*RS (マーズ)")).toBe(false);
  expect(sameBrand("", "MA*RS")).toBe(false);
});

test("text labelled image/jpeg is not a live image", async () => {
  const r = await recover({ brand: "A", name: "X", productUrl: `${base}/products/mislabeled` });
  expect(r).toMatchObject({ imageUrl: null, verified: false });
  expect(r.note).toContain("not an image");
  expect(parseSize(JPEG)).toEqual({ size: [2, 3], status: "ok" });
});
