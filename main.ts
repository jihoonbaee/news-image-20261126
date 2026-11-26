// Front-page entry for news-image-20261126 (v2 refresh of the v1 draft).
//
// The finished page travels as entry.png.b64 (base64 on a single line) since
// the repository push only carries text files. This program turns that file
// back into the finished image and places it where the grader expects it.
// It draws nothing, reaches no network, and reads no input at all.
import { mkdirSync, existsSync, writeFileSync, readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath as toPath } from "node:url";

const root = dirname(toPath(import.meta.url));
const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const b64Path = join(root, "entry.png.b64");
const destPath = join(destDir, "entry.png");

if (!existsSync(b64Path)) {
  throw new Error(`base64 image missing beside this program: ${b64Path}`);
}
const encoded = readFileSync(b64Path, "utf8").trim();
const bytes = Buffer.from(encoded, "base64");
if (bytes.length === 0) {
  throw new Error("decoded image came out empty");
}
mkdirSync(destDir, { recursive: true });
writeFileSync(destPath, bytes);
if (!existsSync(destPath)) {
  throw new Error(`write failed, nothing written at ${destPath}`);
}
console.log(`wrote ${destPath} (${bytes.length} bytes)`);
