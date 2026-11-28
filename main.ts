import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

// The entry is a single pre-rendered image; this runner simply
// delivers it to wherever make.fun expects the output to land.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "./out";
if (!outDir.trim()) {
  throw new Error("MAKEFUN_OUTPUT_DIR is set but empty");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
console.log(`entry.png copied to ${outDir}`);
