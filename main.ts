// FIRST NOTE: Badge Presentation Sprint
// Writes Ucup's FIRST NOTE badge presentation to /output/entry.png.
// The image itself is a fixed asset shipped in this repository
// (assets/entry.png); this program only copies it, so the run is
// deterministic and needs no network, no fonts and no image library.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "assets", "entry.png");
const outDir = "/output";
const dest = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
// Fail loudly instead of shipping a truncated copy: the gate rejects
// anything that is not a whole PNG, so the sizes must match exactly.
const srcSize = statSync(src).size;
const destSize = statSync(dest).size;
if (destSize === 0 || destSize !== srcSize) {
  throw new Error(`copy mismatch: ${src} is ${srcSize} bytes, ${dest} is ${destSize}`);
}
console.log(`wrote ${dest} (${destSize} bytes)`);
