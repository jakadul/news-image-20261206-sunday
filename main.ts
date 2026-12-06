// Sunday 6 December 2026, the world's news on one page. Entry for make.fun's news-image-20261206 (Node 22).
//
// The page is laid out in advance: src/build.py writes an HTML front page with flat SVG drawings and a map, and
// tools/render.py screenshots it at 1024x1024 into entry.png, which is committed. This program does no drawing at
// run time. It copies that PNG to the output folder (no network, no randomness), so the two contest runs write
// identical bytes, and it checks the file against the contest's limits before copying.
//
// Try it: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const picture = fileURLToPath(new URL('./entry.png', import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';

const bytes = readFileSync(picture);
const pngSignature = bytes.subarray(0, 8).toString('hex') === '89504e470d0a1a0a';
if (!pngSignature) throw new Error('entry.png is not a PNG file');
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > MAX_BYTES) throw new Error(`entry.png is ${bytes.length} bytes; the limit is ${MAX_BYTES}`);
if (width > MAX_SIDE || height > MAX_SIDE) throw new Error(`entry.png is ${width}x${height}; the limit is 1024x1024`);

mkdirSync(outputDir, { recursive: true });
copyFileSync(picture, join(outputDir, 'entry.png'));
console.log(`wrote ${join(outputDir, 'entry.png')} (${width}x${height}, ${bytes.length} bytes)`);
