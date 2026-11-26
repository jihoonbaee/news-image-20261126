// Front-page entry for news-image-20261126 (refresh v2 of the v1 draft).
//
// The finished page is shipped as entry.png.b64 (base64 on one line) because
// the repository push carries text files only. This program decodes that
// file back into the finished image and drops it where the grader looks.
// It draws nothing, calls no network, and takes no input.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const encodedPath = join(here, "entry.png.b64");
const outPath = join(outDir, "entry.png");

if (!existsSync(encodedPath)) {
  throw new Error(`encoded image not found next to this program: ${encodedPath}`);
}
const text = readFileSync(encodedPath, "utf8").trim();
const image = Buffer.from(text, "base64");
if (image.length === 0) {
  throw new Error("decoded image is empty");
}
mkdirSync(outDir, { recursive: true });
writeFileSync(outPath, image);
if (!existsSync(outPath)) {
  throw new Error(`write failed, nothing at ${outPath}`);
}
console.log(`wrote ${outPath} (${image.length} bytes)`);
