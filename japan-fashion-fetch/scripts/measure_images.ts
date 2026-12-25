// measure_images.ts — report pixel dimensions of image URLs (one per line
// in the input file). Output: width<TAB>height<TAB>url<TAB>status.
// Only "ok" rows are measurements; other rows print 0x0 and say why, so an
// unsupported format or a failed request is not mistaken for a tiny image.
// Reads at most MAX_BYTES per image, also when a server ignores Range.
import { readFileSync, realpathSync } from "node:fs";

const UA =
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36";
export const MAX_BYTES = 262_144;
const HOSTS_AT_ONCE = 8; // one request at a time per host

export interface Measurement {
  width: number;
  height: number;
  url: string;
  status: string;
}

function jpegSize(b: Uint8Array): [number, number] | null {
  let i = 2;
  while (i + 9 < b.length) {
    if (b[i] !== 0xff) return null;
    const marker = b[i + 1];
    if (marker === 0xff) {
      i++; // fill byte
      continue;
    }
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return [(b[i + 7] << 8) | b[i + 8], (b[i + 5] << 8) | b[i + 6]];
    }
    i += 2 + ((b[i + 2] << 8) | b[i + 3]);
  }
  return null;
}

function pngSize(b: Uint8Array): [number, number] | null {
  if (b.length < 24) return null;
  const v = new DataView(b.buffer, b.byteOffset);
  return [v.getUint32(16), v.getUint32(20)];
}

const ascii = (b: Uint8Array, from: number, to: number) => String.fromCharCode(...b.subarray(from, to));

// Image format from the leading bytes, whatever Content-Type claims.
export function imageFormat(b: Uint8Array): string | null {
  if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return "jpeg";
  if (ascii(b, 0, 8) === "\x89PNG\r\n\x1a\n") return "png";
  if (ascii(b, 0, 4) === "RIFF" && ascii(b, 8, 12) === "WEBP") return "webp";
  if (/^ftypavi[fs]$/.test(ascii(b, 4, 12))) return "avif";
  if (/^GIF8[79]a$/.test(ascii(b, 0, 6))) return "gif";
  return null;
}

export function parseSize(b: Uint8Array): { size: [number, number] | null; status: string } {
  const format = imageFormat(b);
  if (!format) return { size: null, status: "not a recognised image" };
  if (format !== "jpeg" && format !== "png") return { size: null, status: `unsupported format: ${format}` };
  const size = format === "jpeg" ? jpegSize(b) : pngSize(b);
  return { size, status: size ? "ok" : "size not found in header" };
}

export async function readUpTo(res: Response, limit: number): Promise<Uint8Array> {
  if (!res.body) return new Uint8Array();
  const reader = res.body.getReader();
  const out = new Uint8Array(limit);
  let n = 0;
  while (n < limit) {
    const { done, value } = await reader.read();
    if (done) break;
    const part = value.subarray(0, limit - n);
    out.set(part, n);
    n += part.length;
  }
  await reader.cancel();
  return out.subarray(0, n);
}

export async function measure(url: string): Promise<Measurement> {
  const failed = (status: string) => ({ width: 0, height: 0, url, status });
  try {
    const res = await fetch(url, {
      headers: { "User-Agent": UA, Range: `bytes=0-${MAX_BYTES - 1}` },
      signal: AbortSignal.timeout(30_000),
    });
    if (!res.ok) {
      await res.body?.cancel();
      return failed(`HTTP ${res.status}`);
    }
    const { size, status } = parseSize(await readUpTo(res, MAX_BYTES));
    return size ? { width: size[0], height: size[1], url, status } : failed(status);
  } catch (e) {
    return failed(`request failed: ${(e as Error).message}`);
  }
}

export async function measureAll(urls: string[], report: (m: Measurement) => void): Promise<void> {
  const byHost = new Map<string, string[]>();
  for (const url of urls) {
    const host = URL.canParse(url) ? new URL(url).host : "";
    byHost.set(host, [...(byHost.get(host) ?? []), url]);
  }
  const queues = [...byHost.values()];
  const worker = async () => {
    for (let queue = queues.shift(); queue; queue = queues.shift()) {
      let limited = "";
      for (const url of queue) {
        const m: Measurement = limited ? { width: 0, height: 0, url, status: `skipped after ${limited}` } : await measure(url);
        if (/^HTTP (401|403|429|503)$/.test(m.status)) limited = m.status;
        report(m);
      }
    }
  };
  await Promise.all(Array.from({ length: HOSTS_AT_ONCE }, worker));
}

if (process.argv[1] && realpathSync(process.argv[1]) === import.meta.filename) {
  const inputPath = process.argv[2];
  if (!inputPath) {
    console.error("Usage: bun measure_images.ts <urls.txt>");
    process.exit(1);
  }
  const urls = readFileSync(inputPath, "utf8").split("\n").map((l) => l.trim()).filter(Boolean);
  await measureAll(urls, (m) => console.log(`${m.width}\t${m.height}\t${m.url}\t${m.status}`));
}
