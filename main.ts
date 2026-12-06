// Copy entry.png from this directory to the make.fun output directory.
// Standard library only, no network.
// Usage: MAKEFUN_OUTPUT_DIR=out node main.ts   (default: /output)
const fs = require("fs");
const path = require("path");

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const src = path.join(__dirname, "entry.png");
const dest = path.join(outDir, "entry.png");

fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(src, dest);
console.log("copied", src, "->", dest);
