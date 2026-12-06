// Entrypoint: salin entry.png (JPEG 1024x1024) ke direktori output.
// Kontrak bounty: program menulis /output/entry.png, deterministik, tanpa network.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

const bytes = readFileSync(src);
const isJpeg = bytes.length > 3 && bytes[0] === 0xff && bytes[1] === 0xd8 && bytes[2] === 0xff;
const isPng =
  bytes.length > 8 &&
  bytes[0] === 0x89 && bytes[1] === 0x50 && bytes[2] === 0x4e && bytes[3] === 0x47;
if (!isJpeg && !isPng) {
  console.error("warning: entry.png magic bytes are neither JPEG nor PNG");
}
const size = statSync(src).size;
if (size > 1048576) {
  console.error(`warning: entry.png is ${size} bytes, over the 1 MiB limit`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.error(`wrote ${dest} (${size} bytes)`);
