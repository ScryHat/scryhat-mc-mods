// Build the Pages catalog, mirroring release files and READMEs at their repository paths.
//
// Usage: node scripts/build-site.mjs        (no dependencies; Node 20+)

import { createHash } from "node:crypto";
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const out = join(root, "_site");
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

// Checks a list of suggested mods, each with the loaders to list it for per Minecraft version, e.g.
// { "name": "...", "url": "https://...", "versions": { "26.4": ["fabric"] } }.
function checkSuggestions(list, where) {
  if (!Array.isArray(list)) { fail(`${where} must be a list`); return false; }
  for (const mod of list) {
    if (typeof mod?.name !== "string" || !mod.name.trim() || typeof mod.url !== "string" || !mod.url.startsWith("https://")) {
      fail(`${where}: each mod needs a "name" and an https "url"`);
      return false;
    }
    const lists = Object.values(mod.versions ?? {});
    if (!lists.length || lists.some((l) => !Array.isArray(l) || !l.length || l.some((loader) => !LOADERS.includes(loader)))) {
      fail(`${where}: "${mod.name}" needs "versions", with a list of loaders for each`);
      return false;
    }
  }
  return true;
}

function readProject(type, id) {
  const folder = `${type}/${id}`;
  const dir = join(root, folder);
  const isMod = type === "mods";
  const extension = isMod ? ".jar" : ".zip";
  const metadata = isMod ? "mod.json" : "pack.json";
  const metaPath = join(dir, metadata);
  if (!existsSync(metaPath)) return fail(`${folder}/: missing ${metadata}`);
  let meta;
  try { meta = JSON.parse(readFileSync(metaPath, "utf8")); }
  catch (e) { return fail(`${folder}/${metadata}: ${e.message}`); }
  for (const key of ["name", "description"]) {
    if (typeof meta?.[key] !== "string" || !meta[key].trim()) return fail(`${folder}/${metadata}: missing "${key}"`);
  }

  if (!existsSync(join(dir, "README.md"))) fail(`${folder}/: missing README.md`);

  // Version folder -> other Minecraft versions its releases run on, e.g. { "26.4": ["26.4.1"] }.
  const worksOn = meta.worksOn ?? {};
  for (const [mc, others] of Object.entries(worksOn)) {
    if (!existsSync(join(dir, mc))) fail(`${folder}/${metadata}: worksOn names "${mc}", which has no folder`);
    if (!Array.isArray(others) || others.some((v) => typeof v !== "string" || !/^\d+(\.\d+)+$/.test(v))) {
      return fail(`${folder}/${metadata}: worksOn "${mc}" must be a list of Minecraft versions`);
    }
  }

  // Other mods this one suggests but doesn't need.
  const optional = meta.optional ?? [];
  if (!checkSuggestions(optional, `${folder}/${metadata}: optional`)) return;

  const releases = [];
  for (const mc of readdirSync(dir)) {
    const mcDir = join(dir, mc);
    if (mc.startsWith(".") || !statSync(mcDir).isDirectory()) continue;
    const readme = join(mcDir, "README.md");
    if (!existsSync(readme)) fail(`${folder}/${mc}/: missing README.md`);
    else if (!/^## Changelog\s*$/m.test(readFileSync(readme, "utf8"))) fail(`${folder}/${mc}/README.md: missing "## Changelog"`);
    for (const file of readdirSync(mcDir).filter((f) => f.endsWith(extension))) {
      const path = `${folder}/${mc}/${file}`;
      const prefix = `${id}_${mc}_`;
      const parts = file.slice(prefix.length, -extension.length).split("_");
      const version = parts.pop();
      const loader = isMod ? parts.pop() : null;
      if (!file.startsWith(prefix) || !version || parts.length || (isMod && !LOADERS.includes(loader))) {
        fail(`${path}: expected ${prefix}${isMod ? "<fabric|neoforge>_" : ""}<version>${extension}`);
        continue;
      }
      releases.push({
        mc, loader, version, path,
        channel: /-beta(?:\.|$)/i.test(version) ? "beta" : "stable",
        // Every Minecraft version to offer it for; mc is the folder it is in.
        mcs: [...new Set([mc, ...(worksOn[mc] ?? [])])],
        size: statSync(join(mcDir, file)).size,
        requires: isMod ? meta.requirements?.[mc]?.[loader] ?? [] : [],
      });
    }
  }
  if (!releases.length) fail(`${folder}/: no ${extension} files found`);
  releases.sort((a, b) => compareVersions(b.mc, a.mc) || a.loader?.localeCompare(b.loader) || compareVersions(b.version, a.version));

  return {
    id,
    name: meta.name,
    description: meta.description,
    source: meta.source ?? null,
    side: meta.side ?? null,
    optional,
    releases,
  };
}

const catalog = {};
for (const type of ["mods", "datapacks", "resourcepacks"]) {
  catalog[type] = readdirSync(join(root, type), { withFileTypes: true })
    .filter((entry) => entry.isDirectory() && !entry.name.startsWith("."))
    .map((entry) => entry.name).sort().map((id) => readProject(type, id));
}

// Mods suggested whichever ones are selected.
let suggested;
try { suggested = JSON.parse(readFileSync(join(root, "mods/suggested.json"), "utf8")); }
catch (e) { fail(`mods/suggested.json: ${e.message}`); }
if (suggested !== undefined) checkSuggestions(suggested, "mods/suggested.json");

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
for (const [type, projects] of Object.entries(catalog)) {
  for (const project of projects) {
    const projectReadme = join(type, project.id, "README.md");
    mkdirSync(join(out, dirname(projectReadme)), { recursive: true });
    cpSync(join(root, projectReadme), join(out, projectReadme));
    for (const r of project.releases) {
      mkdirSync(join(out, dirname(r.path)), { recursive: true });
      cpSync(join(root, r.path), join(out, r.path));
      if (r.loader === "fabric") {
        const bundle = join(dirname(r.path), `${project.id}_${r.mc}_both_${r.version}.zip`);
        if (existsSync(join(root, bundle))) cpSync(join(root, bundle), join(out, bundle));
      }
      const readme = join(dirname(r.path), "README.md");
      cpSync(join(root, readme), join(out, readme));
    }
  }
}
const { mods } = catalog;
const loaders = LOADERS.filter((l) => mods.some((m) => m.releases.some((r) => r.loader === l)));
const mcVersions = [...new Set(mods.flatMap((m) => m.releases.flatMap((r) => r.mcs)))].sort((a, b) => compareVersions(b, a));
writeFileSync(
  join(out, "mods.json"),
  JSON.stringify({ generated: new Date().toISOString(), loaders, mcVersions, suggested, ...catalog }, null, 2) + "\n",
);
// GitHub Pages runs Jekyll on uploads unless told not to; nothing here needs it.
writeFileSync(join(out, ".nojekyll"), "");

for (const [type, projects] of Object.entries(catalog)) {
  console.log(`${type}: ${projects.length} projects, ${projects.reduce((n, p) => n + p.releases.length, 0)} releases`);
}
