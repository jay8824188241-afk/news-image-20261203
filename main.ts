// news-image-20261203 entry (Node 22, standard library only).
//
// Writes the 3 December 2026 world-news front page held in this
// repository (assets/news.png, 1024x1024) to /output/entry.png.
// The copy is byte-for-byte, so two runs always write the same bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
// /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// The front page itself is composed by compose.py from the generated
// hero illustration in assets/hero.png; the program here only copies
// the finished image, which is all the gate reads.

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./assets/news.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outDir, { recursive: true });
const target = join(outDir, 'entry.png');
copyFileSync(source, target);

// Self-check against the gate's published limits (whole PNG or JPEG,
// at most 1 MiB and 1024x1024). The gate refuses a picture past them,
// not this program, which copies either way; naming any breach on
// stderr lets a local run catch it before submission. The image
// shipped here is a 1024x1024 PNG well under the byte cap.
const MAX_BYTES = 1048576;
const MAX_DIM = 1024;
const head = readFileSync(target).subarray(0, 24);
const isPng =
  head.length >= 24 &&
  head.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a])) &&
  head.toString('ascii', 12, 16) === 'IHDR';
const bytes = statSync(target).size;
if (!isPng) {
  console.error('main.ts: entry.png is not a PNG with a readable IHDR');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (bytes > MAX_BYTES) console.error(`main.ts: entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
  if (width > MAX_DIM || height > MAX_DIM)
    console.error(`main.ts: entry.png is ${width}x${height} pixels (max ${MAX_DIM}x${MAX_DIM})`);
  if (bytes <= MAX_BYTES && width <= MAX_DIM && height <= MAX_DIM)
    console.error(`main.ts: entry.png ${width}x${height}, ${bytes} bytes — within the gate limits`);
}
