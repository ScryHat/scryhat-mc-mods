// Builds the GitHub Pages site into _site/: copies site/, copies every mod jar to the same path it has in the
// repo along with the READMEs of each mod and version folder (the page shows details and changelogs from them), and writes mods.json, the manifest the
// page reads. Jars are found by the naming standard
// <modid>_<minecraft version>_<loader>_<mod version>.jar inside mods/<modid>/<minecraft version>/; each mod folder
// also needs a mod.json with its display name and description. Any mismatch fails the build.
//
// Usage: node scripts/build-site.mjs        (no dependencies; Node 20+)

import { createHash } from "node:crypto";
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const out = join(root, "_site");
const modsRoot = join(root, "mods");
const LOADERS = ["fabric", "neoforge"];

const errors = [];
const fail = (msg) => errors.push(msg);

// Compares dotted versions numerically segment by segment ("26.4.1" > "26.4", "0.10.0" > "0.9.2").
export function compareVersions(a, b) {
  const pa = a.split(/[.+-]/), pb = b.split(/[.+-]/);
  for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
    const x = pa[i], y = pb[i];
    if (x === undefined) return -1;
    if (y === undefined) return 1;
    const nx = Number(x), ny = Number(y);
    const c = Number.isNaN(nx) || Number.isNaN(ny) ? x.localeCompare(y) : nx - ny;
    if (c !== 0) return Math.sign(c);
  }
  return 0;
}

// Parses from the right so a mod id may itself contain underscores.
function parseJarName(file) {
  const parts = file.slice(0, -".jar".length).split("_");
  if (parts.length < 4) return null;
  const version = parts.pop(), loader = parts.pop(), mc = parts.pop();
  return { modid: parts.join("_"), mc, loader, version };
}

const mods = [];
for (const modid of readdirSync(modsRoot).sort()) {
  const modDir = join(modsRoot, modid);
  if (modid.startsWith(".") || !statSync(modDir).isDirectory()) continue;

  const metaPath = join(modDir, "mod.json");
  if (!existsSync(metaPath)) { fail(`mods/${modid}/: missing mod.json`); continue; }
  let meta;
  try { meta = JSON.parse(readFileSync(metaPath, "utf8")); }
  catch (e) { fail(`mods/${modid}/mod.json: ${e.message}`); continue; }
  for (const key of ["name", "description"]) if (!meta[key]) fail(`mods/${modid}/mod.json: missing "${key}"`);

  if (!existsSync(join(modDir, "README.md"))) fail(`mods/${modid}/: missing README.md`);

  const releases = [];
  for (const mc of readdirSync(modDir)) {
    const mcDir = join(modDir, mc);
    if (!statSync(mcDir).isDirectory()) continue;
    const readme = join(mcDir, "README.md");
    if (!existsSync(readme)) fail(`mods/${modid}/${mc}/: missing README.md`);
    else if (!/^## Changelog\s*$/m.test(readFileSync(readme, "utf8"))) fail(`mods/${modid}/${mc}/README.md: missing "## Changelog"`);
    for (const file of readdirSync(mcDir).filter((f) => f.endsWith(".jar"))) {
      const where = `mods/${modid}/${mc}/${file}`;
      const p = parseJarName(file);
      if (!p) { fail(`${where}: name doesn't follow <modid>_<mc>_<loader>_<version>.jar`); continue; }
      if (p.modid !== modid) fail(`${where}: mod id "${p.modid}" doesn't match folder "${modid}"`);
      if (p.mc !== mc) fail(`${where}: Minecraft version "${p.mc}" doesn't match folder "${mc}"`);
      if (!LOADERS.includes(p.loader)) fail(`${where}: unknown loader "${p.loader}"`);
      releases.push({
        mc: p.mc,
        loader: p.loader,
        version: p.version,
        path: `mods/${modid}/${mc}/${file}`,
        size: statSync(join(mcDir, file)).size,
        requires: meta.requirements?.[p.mc]?.[p.loader] ?? [],
      });
    }
  }
  if (releases.length === 0) { fail(`mods/${modid}/: no jars found`); continue; }
  releases.sort((a, b) => compareVersions(b.mc, a.mc) || a.loader.localeCompare(b.loader) || compareVersions(b.version, a.version));

  mods.push({
    id: modid,
    name: meta.name,
    description: meta.description,
    source: meta.source ?? null,
    side: meta.side ?? null,
    releases,
  });
}

if (errors.length) {
  console.error(`Site build failed:\n  ${errors.join("\n  ")}`);
  process.exit(1);
}

rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });
cpSync(join(root, "site"), out, { recursive: true });
// Put a content hash in the stylesheet and script URLs, so a browser never pairs a new page with an old cached file.
let html = readFileSync(join(out, "index.html"), "utf8");
for (const asset of ["style.css", "app.js"]) {
  const hash = createHash("sha256").update(readFileSync(join(out, asset))).digest("hex").slice(0, 10);
  if (!html.includes(`"${asset}"`)) throw new Error(`site/index.html doesn't reference "${asset}"`);
  html = html.replace(`"${asset}"`, `"${asset}?v=${hash}"`);
}
writeFileSync(join(out, "index.html"), html);
for (const mod of mods) {
  const modReadme = join("mods", mod.id, "README.md");
  mkdirSync(join(out, dirname(modReadme)), { recursive: true });
  cpSync(join(root, modReadme), join(out, modReadme));
  for (const r of mod.releases) {
    mkdirSync(join(out, dirname(r.path)), { recursive: true });
    cpSync(join(root, r.path), join(out, r.path));
    const readme = join(dirname(r.path), "README.md");
    cpSync(join(root, readme), join(out, readme));
  }
}
const loaders = LOADERS.filter((l) => mods.some((m) => m.releases.some((r) => r.loader === l)));
const mcVersions = [...new Set(mods.flatMap((m) => m.releases.map((r) => r.mc)))].sort((a, b) => compareVersions(b, a));
writeFileSync(
  join(out, "mods.json"),
  JSON.stringify({ generated: new Date().toISOString(), loaders, mcVersions, mods }, null, 2) + "\n",
);
// GitHub Pages runs Jekyll on uploads unless told not to; nothing here needs it.
writeFileSync(join(out, ".nojekyll"), "");

const jarCount = mods.reduce((n, m) => n + m.releases.length, 0);
console.log(`Built _site/: ${mods.length} mod(s), ${jarCount} jar(s), Minecraft ${mcVersions.join(", ")}`);
