const fs = require("fs");
const path = require("path");

const sourcePath: string = path.join(__dirname, "entry.png");
const outputDir: string = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const destPath: string = path.join(outputDir, "entry.png");

fs.mkdirSync(outputDir, { recursive: true });
const bytes: Buffer = fs.readFileSync(sourcePath);
fs.writeFileSync(destPath, bytes);
process.stdout.write(String(bytes.length) + "\n");
