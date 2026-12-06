// Copy-only entry point: validate the committed entry.png and write the
// same bytes to the output directory. No rendering happens at grade time.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? process.env.OUTPUT_DIR ?? "/output";

const data = readFileSync(src);

// Validate PNG signature.
const SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < SIG.length; i++) {
  if (data[i] !== SIG[i]) throw new Error("entry.png: bad PNG signature");
}

// Validate IHDR width/height are 1024x1024 (big-endian at bytes 16..24).
if (data.length < 33 || data.toString("ascii", 12, 16) !== "IHDR") {
  throw new Error("entry.png: missing IHDR chunk");
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png: expected 1024x1024, got ${width}x${height}`);
}
if (data.length > 1024 * 1024) {
  throw new Error(`entry.png: ${data.length} bytes exceeds 1 MiB limit`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), data);
console.log(`entry.png copied (${data.length} bytes, ${width}x${height}) -> ${outDir}`);
