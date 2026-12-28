// Open a GitHub issue for each new Minecraft release, and keep the open ones up to date.
//
// Usage: node scripts/check-minecraft-versions.mjs --dry-run [--since <date>]   print the issues, change nothing
//        node scripts/check-minecraft-versions.mjs                              needs GITHUB_TOKEN and GITHUB_REPOSITORY
//
// No dependencies; Node 20+. Run daily by .github/workflows/minecraft-versions.yml.

import { readdirSync, readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

// Releases up to this moment (26.4.1) were handled before this check existed.
const SINCE = "2026-12-17T14:36:40+00:00";
const ASSIGNEE = "tylercrocker";
const BOT = "github-actions[bot]";

const MANIFEST = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json";
const FABRIC_API = "https://maven.fabricmc.net/net/fabricmc/fabric-api/fabric-api/maven-metadata.xml";
const NEOFORGE = "https://maven.neoforged.net/api/maven/versions/releases/net/neoforged/neoforge";

const marker = (version) => `<!-- minecraft-version: ${version} -->`;

async function get(url) {
  const res = await fetch(url, { signal: AbortSignal.timeout(30_000) });
  if (!res.ok) throw new Error(`${url}: HTTP ${res.status}`);
  return res;
}

// Full releases (no snapshots, pre-releases or release candidates) published after `since`, oldest first.
export function newReleases(manifest, since) {
  return manifest.versions
    .filter((v) => v.type === "release" && Date.parse(v.releaseTime) > Date.parse(since))
    .sort((a, b) => Date.parse(a.releaseTime) - Date.parse(b.releaseTime));
}

// Minecraft versions are <year>.<drop>[.<patch>]: 26.4.1 is a patch of 26.4.
export function parseVersion(id) {
  const [year, drop, patch] = id.split(".");
  return { line: `${year}.${drop}`, isPatch: patch !== undefined };
}

export const fabricApiFor = (id, versions) => versions.filter((v) => v.endsWith(`+${id}`)).at(-1) ?? null;

// NeoForge always writes the patch: 26.4.0.34-beta is for 26.4, 26.4.1.4-beta for 26.4.1.
export const neoForgeFor = (id, versions) => {
  const prefix = parseVersion(id).isPatch ? `${id}.` : `${id}.0.`;
  return versions.filter((v) => v.startsWith(prefix)).at(-1) ?? null;
};

function readMods() {
  return readdirSync(join(root, "mods"), { withFileTypes: true }).filter((e) => e.isDirectory()).map(({ name: id }) => {
    const dir = join(root, "mods", id);
    const meta = JSON.parse(readFileSync(join(dir, "mod.json"), "utf8"));
    const folders = readdirSync(dir, { withFileTypes: true }).filter((e) => e.isDirectory()).map((e) => e.name);
    return { name: meta.name, source: meta.source, folders, worksOn: meta.worksOn ?? {} };
  });
}

export function modStatus(mod, id) {
  if (mod.folders.includes(id)) return "✅ has its own release";
  const via = Object.keys(mod.worksOn).find((mc) => mod.worksOn[mc].includes(id));
  if (via) return `✅ covered by the ${via} release`;
  const { line, isPatch } = parseVersion(id);
  if (isPatch && mod.folders.some((mc) => parseVersion(mc).line === line)) return `❌ not listed yet, has a ${line} release to test`;
  return "❌ no release";
}

export function issueFor(release, { fabric, neoforge, mods }) {
  const { id } = release;
  const { line, isPatch } = parseVersion(id);
  const loader = (versions, find) => {
    if (!versions) return "couldn't check";
    const found = find(id, versions);
    return found ? `✅ \`${found}\`` : "❌ not out yet";
  };
  const next = isPatch
    ? `This is a patch of ${line}. Check that each mod's ${line} release still runs on it. If it does, add \`${id}\` to ` +
      `\`worksOn\` in the mod's \`mod.json\` so the download site offers it. If the patch breaks a mod, that mod needs its own ${id} release.`
    : `This is a new version, not a patch, so each mod needs a port and a release for it. The current releases aren't expected to run on it.`;
  return {
    title: `Minecraft ${id} is out (${isPatch ? `patch of ${line}` : "new version"})`,
    body: [
      marker(id),
      `Mojang released **Minecraft ${id}** on ${release.releaseTime.slice(0, 10)}.`,
      next,
      "| Needed for | Latest build |\n|---|---|\n" +
        `| Fabric (Fabric API) | ${loader(fabric, fabricApiFor)} |\n| NeoForge | ${loader(neoforge, neoForgeFor)} |`,
      `| Mod | On ${id} |\n|---|---|\n` +
        mods.map((m) => `| ${m.source ? `[${m.name}](${m.source})` : m.name} | ${modStatus(m, id)} |`).join("\n"),
      "_The daily version check rewrites this text while the issue is open, so put notes in comments. " +
        "Close the issue when you're done with this version; it won't be opened again._",
    ].join("\n\n") + "\n",
  };
}

async function github(method, path, body) {
  const res = await fetch(`${process.env.GITHUB_API_URL ?? "https://api.github.com"}/repos/${process.env.GITHUB_REPOSITORY}${path}`, {
    method,
    headers: {
      Accept: "application/vnd.github+json",
      Authorization: `Bearer ${process.env.GITHUB_TOKEN}`,
      "X-GitHub-Api-Version": "2022-11-28",
    },
    body: body && JSON.stringify(body),
    signal: AbortSignal.timeout(30_000),
  });
  if (!res.ok) throw new Error(`${method} ${path}: HTTP ${res.status} ${await res.text()}`);
  return res.json();
}

// Only this check's own issues count: in a public repository anyone can open one that contains the marker.
async function ownIssues() {
  const issues = [];
  for (let page = 1; ; page++) {
    const batch = await github("GET", `/issues?state=all&per_page=100&page=${page}`);
    issues.push(...batch.filter((i) => !i.pull_request && i.user?.login === BOT));
    if (batch.length < 100) return issues;
  }
}

async function main(args) {
  const dryRun = args.includes("--dry-run");
  const since = args.includes("--since") ? args[args.indexOf("--since") + 1] : SINCE;
  if (Number.isNaN(Date.parse(since))) throw new Error("--since needs a date, such as 2026-12-01");
  if (!dryRun && args.includes("--since")) throw new Error("--since only works with --dry-run");
  if (!dryRun && !(process.env.GITHUB_TOKEN && process.env.GITHUB_REPOSITORY)) {
    throw new Error("Set GITHUB_TOKEN and GITHUB_REPOSITORY, or use --dry-run");
  }

  const releases = newReleases(await (await get(MANIFEST)).json(), since);
  if (!releases.length) return console.log("No new Minecraft releases.");

  // A Maven outage shouldn't hold back the news: the issue says it couldn't check, and the next run fills it in.
  const orNull = (promise) => promise.catch((e) => (console.warn(`::warning::${e.message}`), null));
  const [fabric, neoforge] = await Promise.all([
    orNull(get(FABRIC_API).then(async (r) => [...(await r.text()).matchAll(/<version>([^<]+)<\/version>/g)].map((m) => m[1]))),
    orNull(get(NEOFORGE).then(async (r) => (await r.json()).versions)),
  ]);
  const facts = { fabric, neoforge, mods: readMods() };

  const existing = dryRun ? [] : await ownIssues();
  for (const release of releases) {
    const issue = issueFor(release, facts);
    if (dryRun) {
      console.log(`# ${issue.title}\n\n${issue.body}`);
      continue;
    }
    const found = existing.find((i) => i.body?.includes(marker(release.id)));
    if (!found) {
      const created = await github("POST", "/issues", { ...issue, assignees: [ASSIGNEE] });
      console.log(`${release.id}: opened ${created.html_url}`);
    } else if (found.state === "open" && found.body.replaceAll("\r\n", "\n").trim() !== issue.body.trim()) {
      await github("PATCH", `/issues/${found.number}`, { body: issue.body });
      console.log(`${release.id}: updated ${found.html_url}`);
    } else {
      console.log(`${release.id}: nothing to change in ${found.html_url} (${found.state})`);
    }
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main(process.argv.slice(2)).catch((e) => {
    console.error(e.message);
    process.exitCode = 1;
  });
}
