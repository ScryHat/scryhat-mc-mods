// The active type scopes both the version picker and the selection, since project IDs can overlap.

const FFLATE_URL = "https://cdn.jsdelivr.net/npm/fflate@0.8.2/esm/browser.js";
const MARKED_URL = "https://cdn.jsdelivr.net/npm/marked@15.0.12/lib/marked.esm.js";
const REPO = "https://github.com/ScryHat/scryhat-mc-mods";
const LOADER_NAMES = { fabric: "Fabric", neoforge: "NeoForge" };
const TYPES = { mods: "mod", datapacks: "datapack", resourcepacks: "resource pack" };
const PACK_HINTS = {
  datapacks: "Put each pack ZIP in your world's datapacks folder, then reopen the world or run /reload.",
  resourcepacks: "Put each pack ZIP in resourcepacks, then enable it in Options → Resource Packs.",
};
const INSTALL_GUIDES = {
  datapacks: `${REPO}/tree/main/datapacks`,
  resourcepacks: `${REPO}/tree/main/resourcepacks`,
  fabric: `${REPO}#installing-a-fabric-mod`,
  neoforge: `${REPO}#installing-a-neoforge-mod`,
};
const REQUIREMENT_LINKS = {
  "Fabric Loader": () => "https://fabricmc.net/use/installer/",
  "Fabric API": (mc) => `https://modrinth.com/mod/fabric-api/versions?g=${encodeURIComponent(mc)}`,
  "NeoForge": () => "https://neoforged.net/",
};
// Every link that leaves the site opens in a new tab.
const NEW_TAB = `target="_blank" rel="noopener"`;
const SIDES = { both: "Client and server", client: "Client only", server: "Server only" };

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

function compareVersions(a, b) {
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

function formatSize(bytes) {
  return bytes < 1024 * 1024 ? `${Math.round(bytes / 1024)} KB` : `${(bytes / 1024 / 1024).toFixed(1)} MB`;
}

const state = {
  data: null,
  type: "mods",
  channel: "stable",
  preparing: false,
  get projects() {
    return this.data[this.type].map((project) => ({
      ...project, releases: project.releases.filter((r) => (r.channel ?? "stable") === this.channel),
    })).filter((project) => project.releases.length);
  },
  get guide() { return INSTALL_GUIDES[this.type === "mods" ? this.loader : this.type]; },
  loader: "fabric",
  mc: null,
  // mod id -> chosen mod version; a mod is selected when it has an entry.
  selected: new Map(),
};

function matchesLoader(r) {
  return state.type !== "mods" || r.loader === state.loader;
}

function releasesFor(mod) {
  // The same mod version can be in two folders that both fit; keep the one made for exactly this Minecraft version.
  return mod.releases
    .filter((r) => matchesLoader(r) && r.mcs.includes(state.mc))
    .sort((a, b) => compareVersions(b.version, a.version) || (b.mc === state.mc) - (a.mc === state.mc))
    .filter((r, i, all) => r.version !== all[i - 1]?.version);
}

// The release a mod's card shows: the chosen version, or else the latest.
function shownRelease(mod) {
  const releases = releasesFor(mod);
  return releases.find((r) => r.version === state.selected.get(mod.id)) ?? releases[0];
}

// The README of the version folder a release is in, which isn't always the picked Minecraft version's.
function versionReadme(mod, release) {
  return `${state.type}/${mod.id}/${release.mc}/README.md`;
}

function mcVersions() {
  const versions = state.projects.flatMap((m) => m.releases.filter(matchesLoader).flatMap((r) => r.mcs));
  return [...new Set(versions)].sort((a, b) => compareVersions(b, a));
}

function selectedReleases() {
  return state.projects
    .filter((m) => state.selected.has(m.id))
    .map((m) => ({ mod: m, release: releasesFor(m).find((r) => r.version === state.selected.get(m.id)) }))
    .filter((x) => x.release);
}

function syncUrl() {
  const params = new URLSearchParams({ type: state.type });
  if (state.channel === "beta") params.set("channel", "beta");
  if (state.type === "mods") params.set("loader", state.loader);
  if (state.mc) params.set("mc", state.mc);
  history.replaceState(null, "", `?${params}`);
}

// --- Rendering -------------------------------------------------------------------------------------------

function renderPicker() {
  $("type").value = state.type;
  $("channel").value = state.channel;
  $("channel-field").hidden = state.type !== "mods";
  $("beta-warning").hidden = state.channel !== "beta";
  $("loader-field").hidden = state.type !== "mods";
  $("loaders").innerHTML = state.data.loaders
    .map((l) => `<input type="radio" name="loader" id="loader-${l}" value="${l}"${l === state.loader ? " checked" : ""}>` +
                `<label for="loader-${l}">${esc(LOADER_NAMES[l] ?? l)}</label>`)
    .join("");
  const versions = mcVersions();
  if (!versions.includes(state.mc)) state.mc = versions[0];
  $("mc").parentElement.hidden = !versions.length;
  $("mc").innerHTML = versions.map((v) => `<option${v === state.mc ? " selected" : ""}>${esc(v)}</option>`).join("");
}

function renderMods() {
  const available = [], unavailable = [];
  for (const mod of state.projects) (releasesFor(mod).length ? available : unavailable).push(mod);

  // Drop selections that don't exist for this combination; keep a chosen version only if it still exists.
  for (const [id, version] of state.selected) {
    const mod = available.find((m) => m.id === id);
    if (!mod) state.selected.delete(id);
    else if (!releasesFor(mod).some((r) => r.version === version)) state.selected.set(id, releasesFor(mod)[0].version);
  }

  const target = state.type === "mods" ? `${LOADER_NAMES[state.loader]} ${state.mc}` : `Minecraft ${state.mc}`;
  const noun = TYPES[state.type];
  $("mods-heading").textContent = available.length
    ? `${available.length} ${noun}${available.length === 1 ? "" : "s"} for ${target}`
    : `No ${state.channel === "beta" ? "beta " : ""}${noun}s published yet`;
  $("mods").innerHTML = available.map((mod) => {
    const releases = releasesFor(mod);
    const release = shownRelease(mod);
    const isSelected = state.selected.has(mod.id);
    // Only offer a version choice when there is one; the tag beside the name always shows the chosen version.
    const versionControl = releases.length > 1
      ? `<span>Version <select data-version-for="${esc(mod.id)}" aria-label="${esc(mod.name)} version">` +
        releases.map((r, i) => `<option value="${esc(r.version)}"${r.version === release.version ? " selected" : ""}>${esc(r.version)}${i === 0 ? " (latest)" : ""}</option>`).join("") +
        `</select></span>`
      : "";
    return `
      <li class="mod${isSelected ? " selected" : ""}" data-mod="${esc(mod.id)}">
        <input type="checkbox" id="pick-${esc(mod.id)}"${isSelected ? " checked" : ""}>
        <div class="mod-title">
          <label for="pick-${esc(mod.id)}"><strong>${esc(mod.name)}</strong></label>
          <span class="tag">${esc(release.version)}</span>
          ${release.channel === "beta" ? '<strong class="tag">Beta</strong>' : ""}
        </div>
        <p class="mod-desc">${esc(mod.description)}</p>
        <div class="mod-meta">
          ${versionControl}
          <span class="size">${formatSize(release.size)}</span>
          ${mod.side ? `<span>${esc(SIDES[mod.side] ?? mod.side)}</span>` : ""}
          <a href="${REPO}/blob/main/${state.type}/${esc(mod.id)}/README.md" data-dialog="details" ${NEW_TAB}>Details</a>
          <a href="${REPO}/blob/main/${esc(versionReadme(mod, release))}#changelog" data-dialog="changelog" ${NEW_TAB}>Changelog</a>
          ${mod.source ? `<a href="${esc(mod.source)}" ${NEW_TAB}>Source</a>` : ""}
        </div>
      </li>`;
  }).join("");

  const un = $("unavailable");
  un.hidden = unavailable.length === 0;
  if (unavailable.length) {
    un.querySelector("summary").textContent = `${unavailable.length} more not available for ${target}`;
    un.querySelector("ul").innerHTML = unavailable.map((mod) => {
      const combos = [...new Set(mod.releases.flatMap((r) => r.mcs.map((mc) => r.loader ? `${LOADER_NAMES[r.loader]} ${mc}` : mc)))];
      return `<li><strong>${esc(mod.name)}</strong>: available for ${esc(combos.join(", "))}</li>`;
    }).join("");
  }
  $("mods-section").hidden = false;
  renderSelection();
}

// Mods to suggest with the given ones, where they exist for the picked loader and Minecraft version: those the
// given mods suggest, then the site-wide ones. Merged by name; suggestedBy is empty for a site-wide one that none
// of the given mods suggests.
function suggestedMods(mods) {
  const suggested = new Map();
  if (state.type !== "mods") return suggested;
  const add = ({ name, url, versions }, by) => {
    if (!versions[state.mc]?.includes(state.loader)) return;
    if (!suggested.has(name)) suggested.set(name, { url, suggestedBy: [] });
    if (by) suggested.get(name).suggestedBy.push(by);
  };
  for (const mod of mods) for (const other of mod.optional) add(other, mod.name);
  for (const other of state.data.suggested) add(other);
  return suggested;
}

// Requirements of the selected mods (or of every listed mod when none is selected), merged by name with the
// highest minimum and lowest exclusive upper bound, plus the suggested mods.
function renderNeeds() {
  const picked = selectedReleases();
  const releases = picked.length ? picked.map((x) => x.release) : state.projects.map((m) => releasesFor(m)[0]).filter(Boolean);
  const needs = new Map();
  for (const r of releases) {
    for (const req of r.requires) {
      const range = needs.get(req.name) ?? {};
      if (req.min !== "*" && (!range.min || compareVersions(req.min, range.min) > 0)) range.min = req.min;
      if (req.below && (!range.below || compareVersions(req.below, range.below) < 0)) range.below = req.below;
      needs.set(req.name, range);
    }
  }
  const suggested = suggestedMods(picked.map((x) => x.mod));
  $("suggested").hidden = suggested.size === 0;
  $("suggested-list").innerHTML = [...suggested].map(([name, { url, suggestedBy }]) =>
    `<li><a href="${esc(url)}" ${NEW_TAB}>${esc(name)}</a>${suggestedBy.length ? ` (suggested by ${esc(suggestedBy.join(", "))})` : ""}</li>`).join("");
  const hint = PACK_HINTS[state.type];
  $("needs").hidden = !hint && needs.size === 0;
  $("needs-heading").textContent = hint ? `Installing ${TYPES[state.type]}s` : picked.length ? "You'll also need" : "These mods need";
  $("needs-list").innerHTML = [...needs].map(([name, { min, below }]) => {
    const link = REQUIREMENT_LINKS[name]?.(state.mc);
    const label = link ? `<a href="${esc(link)}" ${NEW_TAB}>${esc(name)}</a>` : esc(name);
    const version = min ? `${min} or newer` : `for Minecraft ${state.mc}`;
    return `<li>${label} ${esc(version)}${below ? `, below ${esc(below)}` : ""}</li>`;
  }).join("");
  $("install-hint").innerHTML =
    `${hint ?? `New to ${esc(LOADER_NAMES[state.loader])}?`} Follow the <a href="${state.guide}" ${NEW_TAB}>installation guide</a>.`;
}

function renderSelection() {
  const picked = selectedReleases();
  const total = picked.reduce((n, x) => n + x.release.size, 0);
  const available = state.projects.filter((m) => releasesFor(m).length);
  $("summary").textContent = picked.length
    ? `${picked.length} selected · ${formatSize(total)}`
    : `No ${TYPES[state.type]}s selected`;
  const button = $("download");
  button.disabled = state.preparing || picked.length === 0;
  button.textContent = state.preparing ? "Preparing…" : picked.length > 1 ? "Download zip" : "Download";
  $("toggle-all").textContent = picked.length === available.length ? "Select none" : "Select all";
  $("toggle-all").hidden = available.length === 0;
  for (const li of document.querySelectorAll(".mod")) {
    const on = state.selected.has(li.dataset.mod);
    li.classList.toggle("selected", on);
    li.querySelector("input[type=checkbox]").checked = on;
    const tag = li.querySelector(".tag");
    const mod = state.projects.find((m) => m.id === li.dataset.mod);
    const release = shownRelease(mod);
    tag.textContent = release.version;
    li.querySelector(".size").textContent = formatSize(release.size);
    li.querySelector("[data-dialog=changelog]").href = `${REPO}/blob/main/${versionReadme(mod, release)}#changelog`;
    const select = li.querySelector("select");
    if (select) select.value = release.version;
  }
  renderNeeds();
}

// --- Details and changelog dialog ------------------------------------------------------------------------

// A mod's README without its title and "## Downloads", which this page already covers.
function detailsSection(markdown) {
  const [intro, ...sections] = markdown.split(/^## /m);
  return intro.replace(/^# .*\n/, "") + sections.filter((s) => !/^Downloads\s*\n/.test(s)).map((s) => `## ${s}`).join("");
}

// The part of a version folder's README under "## Changelog", up to the next heading of the same level.
function changelogSection(markdown) {
  const section = markdown.split(/^## /m).find((s) => /^Changelog\s*\n/.test(s));
  if (!section) throw new Error("no changelog found");
  return section.slice(section.indexOf("\n") + 1);
}

// Counts openings, so a slow response can't replace the content of a dialog opened after it.
let dialogRequest = 0;

// Shows part of a README from the site; `extract` picks the part, and `tag` is a small label beside the title.
async function openReadme({ title, tag, path, extract, githubUrl }) {
  const request = ++dialogRequest;
  const body = $("readme-body");
  $("readme-title").textContent = title;
  $("readme-tag").textContent = tag ?? "";
  $("readme-tag").hidden = !tag;
  $("readme-github").href = githubUrl;
  body.innerHTML = `<p class="hint">Loading…</p>`;
  $("readme").showModal();
  let content;
  try {
    const [{ marked }, markdown] = await Promise.all([
      import(MARKED_URL),
      fetch(path, { cache: "no-cache" }).then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.text();
      }),
    ]);
    content = document.createElement("template");
    content.innerHTML = marked.parse(extract(markdown.replace(/\r\n/g, "\n")));
    // Relative links in the README are relative to its place on GitHub.
    for (const a of content.content.querySelectorAll("a[href]")) {
      a.href = new URL(a.getAttribute("href"), githubUrl).href;
      a.target = "_blank";
      a.rel = "noopener";
    }
  } catch (e) {
    console.error(e);
    if (request === dialogRequest) body.innerHTML = `<p>Couldn't load this (${esc(e.message)}). You can read it on GitHub instead.</p>`;
    return;
  }
  if (request !== dialogRequest) return;
  body.replaceChildren(content.content);
  body.scrollTop = 0;
}

function openDetails(mod, githubUrl) {
  openReadme({ title: mod.name, path: `${state.type}/${mod.id}/README.md`, extract: detailsSection, githubUrl });
}

function openChangelog(mod, githubUrl) {
  const release = shownRelease(mod);
  openReadme({
    title: `${mod.name} changelog`,
    tag: `Minecraft ${release.mc}`,
    path: versionReadme(mod, release),
    extract: changelogSection,
    githubUrl,
  });
}

// --- Downloading -----------------------------------------------------------------------------------------

function saveBlob(blob, name) {
  const url = URL.createObjectURL(blob);
  const a = Object.assign(document.createElement("a"), { href: url, download: name });
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
}

function installText(picked) {
  const hint = PACK_HINTS[state.type];
  if (hint) return [
    `ScryHat ${TYPES[state.type]}s for Minecraft ${state.mc}`, "",
    "Extract this bundle once. Leave the individual pack ZIPs intact.", hint, "",
    ...picked.map(({ release }) => release.path.split("/").pop()), "", state.guide,
  ].join("\r\n");
  const lines = [
    `ScryHat mods for ${LOADER_NAMES[state.loader]}, Minecraft ${state.mc}`,
    "",
    "Put every .jar from this zip in your mods folder:",
    "  Windows: %APPDATA%\\.minecraft\\mods",
    "  macOS:   ~/Library/Application Support/minecraft/mods",
    "  Linux:   ~/.minecraft/mods",
    "",
    "Mods:",
    ...picked.map(({ mod, release }) => `  ${mod.name} ${release.version}  (${release.path.split("/").pop()})`),
  ];
  const needs = $("needs-list").innerText.trim();
  if (needs) lines.push("", "You also need:", ...needs.split("\n").map((l) => `  ${l}`));
  const suggested = [...suggestedMods(picked.map((x) => x.mod))];
  if (suggested.length) {
    lines.push("", "Suggested:", ...suggested.map(([name, { url, suggestedBy }]) =>
      `  ${name}${suggestedBy.length ? ` (suggested by ${suggestedBy.join(", ")})` : ""}: ${url}`));
  }
  lines.push("", `Full installation guide: ${state.guide}`, "");
  return lines.join("\r\n");
}

async function download() {
  const picked = selectedReleases();
  if (picked.length === 0) return;
  try {
    if (picked.length === 1) {
      const { release } = picked[0];
      const a = Object.assign(document.createElement("a"), { href: release.path, download: release.path.split("/").pop() });
      a.click();
      return;
    }
    state.preparing = true;
    renderSelection();
    const instructions = installText(picked);
    const name = `scryhat-${state.type}_${state.mc}${state.type === "mods" ? `_${state.loader}` : ""}.zip`;
    const [fflate, ...entries] = await Promise.all([
      import(FFLATE_URL),
      ...picked.map(async ({ release }) => {
        const res = await fetch(release.path);
        if (!res.ok) throw new Error(`${release.path}: HTTP ${res.status}`);
        return [release.path.split("/").pop(), new Uint8Array(await res.arrayBuffer())];
      }),
    ]);
    const files = Object.fromEntries(entries);
    files["INSTALL.txt"] = fflate.strToU8(instructions);
    const zipped = fflate.zipSync(files, { level: 0 });
    saveBlob(new Blob([zipped], { type: "application/zip" }), name);
  } catch (e) {
    console.error(e);
    alert(`The download failed: ${e.message}`);
  } finally {
    state.preparing = false;
    renderSelection();
  }
}

// --- Wiring ----------------------------------------------------------------------------------------------

function refresh() {
  renderPicker();
  renderMods();
  syncUrl();
}

function bindEvents() {
  $("type").addEventListener("change", (e) => {
    state.selected.clear();
    state.type = e.target.value;
    state.channel = "stable";
    refresh();
  });
  $("channel").addEventListener("change", (e) => {
    state.selected.clear();
    state.channel = e.target.value;
    refresh();
  });
  $("loaders").addEventListener("change", (e) => { state.loader = e.target.value; refresh(); });
  $("mc").addEventListener("change", (e) => { state.mc = e.target.value; renderMods(); syncUrl(); });

  // A click anywhere on a card toggles it. A click on the name's label is skipped here: the browser forwards it
  // to the checkbox as a click of its own, which lands here.
  $("mods").addEventListener("click", (e) => {
    const li = e.target.closest(".mod");
    if (!li || e.target.closest("a, select, label")) return;
    const id = li.dataset.mod;
    if (state.selected.has(id)) state.selected.delete(id);
    else {
      const mod = state.projects.find((m) => m.id === id);
      state.selected.set(id, releasesFor(mod)[0].version);
    }
    renderSelection();
  });
  $("mods").addEventListener("change", (e) => {
    const id = e.target.dataset.versionFor;
    if (!id) return;
    state.selected.set(id, e.target.value);
    renderSelection();
  });

  // A plain click opens the details or changelog here; ctrl-click and the like still follow the link to GitHub.
  $("mods").addEventListener("click", (e) => {
    const link = e.target.closest("[data-dialog]");
    if (!link || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    const mod = state.projects.find((m) => m.id === link.closest(".mod").dataset.mod);
    (link.dataset.dialog === "details" ? openDetails : openChangelog)(mod, link.href);
  });
  // The dialog has no padding of its own, so a click that lands on it directly is on the backdrop.
  $("readme").addEventListener("click", (e) => { if (e.target === e.currentTarget) e.currentTarget.close(); });

  $("toggle-all").addEventListener("click", () => {
    const available = state.projects.filter((m) => releasesFor(m).length);
    if (state.selected.size === available.length) state.selected.clear();
    else for (const m of available) if (!state.selected.has(m.id)) state.selected.set(m.id, releasesFor(m)[0].version);
    renderSelection();
  });

  $("download").addEventListener("click", download);
}

async function init() {
  try {
    const res = await fetch("mods.json", { cache: "no-cache" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    state.data = await res.json();
  } catch (e) {
    $("status").textContent = `Couldn't load the catalog (${e.message}).`;
    $("status").classList.add("error");
    return;
  }
  $("status").hidden = true;

  const params = new URLSearchParams(location.search);
  const loader = params.get("loader");
  state.loader = state.data.loaders.includes(loader) ? loader : state.data.loaders[0];
  const type = params.get("type");
  if (Object.hasOwn(TYPES, type)) state.type = type;
  if (state.type === "mods" && params.get("channel") === "beta") state.channel = "beta";
  state.mc = params.get("mc");

  bindEvents();
  refresh();
}

init();
