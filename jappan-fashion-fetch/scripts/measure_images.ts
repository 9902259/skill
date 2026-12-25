// measure_images.ts — report pixel dimensions of image URLs (one per line
// in the input file). Output: width<TAB>height<TAB>url ; 0x0 = unmeasured.
"use strict";

const UA =
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36";

function jpegSize(b: Uint8Array): [number, number] | null {
  let i = 2;
  while (i + 9 < b.length) {
    if (b[i] !== 0xff) return null;
    const marker = b[i + 1];
    const len = (b[i + 2] << 8) | b[i + 3];
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      const h = (b[i + 5] << 8) | b[i + 6];
      const w = (b[i + 7] << 8) | b[i + 8];
      return [w, h];
    }
    i += 2 + len;
  }
  return null;
}

function pngSize(b: Uint8Array): [number, number] | null {
  if (b.length < 24) return null;
  const w = (b[16] << 24) | (b[17] << 16) | (b[18] << 8) | b[19];
  const h = (b[20] << 24) | (b[21] << 16) | (b[22] << 8) | b[23];
  return [w, h];
}

async function measure(url: string): Promise<[number, number]> {
  try {
    const res = await fetch(url, { headers: { "User-Agent": UA, Range: "bytes=0-262143" } });
    if (!res.ok && res.status !== 206) return [0, 0];
    const b = new Uint8Array(await res.arrayBuffer());
    if (b[0] === 0xff && b[1] === 0xd8) return jpegSize(b) ?? [0, 0];
    if (b[0] === 0x89 && b[1] === 0x50) return pngSize(b) ?? [0, 0];
    return [0, 0];
  } catch {
    return [0, 0];
  }
}

const urls = (await Bun.file(process.argv[2]).text()).split("\n").filter(Boolean);
const CONCURRENCY = 8;
let idx = 0;
async function worker(): Promise<void> {
  while (idx < urls.length) {
    const url = urls[idx++];
    const [w, h] = await measure(url);
    console.log(`${w}\t${h}\t${url}`);
  }
}
await Promise.all(Array.from({ length: CONCURRENCY }, worker));
