// Search page for data/search-index.json. No libraries; works from GitHub Pages or any static server.
"use strict";

const TYPES = { name: "Names", copy: "Copied cars", colour: "Colours", review: "SixM tests" };
const PAGE = 60;
const $ = (id) => document.getElementById(id);
let INDEX = [], COPIES = null, REVIEW = null, NAMES = null;
let type = "", shown = PAGE, last = [];

// the game's name hash: Jenkins one-at-a-time over the lower-case name
function joaat(s) {
  let h = 0;
  for (const c of new TextEncoder().encode(s.toLowerCase())) {
    h = (h + c) >>> 0;
    h = (h + (h << 10)) >>> 0;
    h = (h ^ (h >>> 6)) >>> 0;
  }
  h = (h + (h << 3)) >>> 0;
  h = (h ^ (h >>> 11)) >>> 0;
  h = (h + (h << 15)) >>> 0;
  return h.toString(16).padStart(8, "0");
}
console.assert(joaat("cmn_paint1_colour_black") === "cd483452");

const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function hi(text, words) {
  let out = esc(text);
  for (const w of words) {
    if (w.length < 2) continue;
    out = out.replace(new RegExp("(" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig"), "<mark>$1</mark>");
  }
  return out;
}

async function json(path) {
  const r = await fetch(path);
  if (!r.ok) throw new Error(path + ": " + r.status);
  return r.json();
}

function readHash() {
  const p = new URLSearchParams(location.hash.slice(1));
  $("q").value = p.get("q") || "";
  type = TYPES[p.get("t")] ? p.get("t") : "";
}
function writeHash() {
  const p = new URLSearchParams();
  if ($("q").value) p.set("q", $("q").value);
  if (type) p.set("t", type);
  history.replaceState(null, "", p.toString() ? "#" + p : location.pathname);
}

function search() {
  const q = $("q").value.trim().toLowerCase();
  const words = q.split(/\s+/).filter(Boolean);
  const counts = {};
  const res = [];
  for (const r of INDEX) {
    if (words.length && !words.every((w) => r.hay.includes(w))) continue;
    counts[r.t] = (counts[r.t] || 0) + 1;
    if (type && r.t !== type) continue;
    let score = 0;
    for (const w of words) {
      if (r.h === w) score += 100;
      if (r.lt === w) score += 80;
      else if (r.lt.startsWith(w)) score += 20;
      else if (r.lt.includes(w)) score += 8;
    }
    res.push([score, r]);
  }
  res.sort((a, b) => b[0] - a[0]);
  last = res.map((x) => x[1]);
  shown = PAGE;
  drawTypes(counts);
  drawHash(q);
  draw(words);
  writeHash();
}

function drawTypes(counts) {
  const all = Object.values(counts).reduce((a, b) => a + b, 0);
  const btn = (t, label, n) => `<button data-t="${t}" aria-pressed="${type === t}">${label}<small>${n || 0}</small></button>`;
  $("types").innerHTML = btn("", "Everything", all) + Object.entries(TYPES).map(([t, l]) => btn(t, l, counts[t])).join("");
}

function drawHash(q) {
  const box = $("hash");
  if (/^[a-z0-9_]{3,}$/.test(q) && !/^[0-9a-f]{8}$/.test(q)) {
    const h = joaat(q);
    const known = NAMES && NAMES.get(h);
    box.hidden = false;
    box.innerHTML = `joaat(<code>${esc(q)}</code>) = <code class="h">${h}</code> ` +
      (known ? `: known as <b>${esc(known)}</b>` : INDEX.some((r) => r.hay.includes(h))
        ? `: this code appears in the data, <a href="#q=${h}">show it</a>` : ": not in our data (yet)");
  } else box.hidden = true;
}

function draw(words) {
  const list = last.slice(0, shown);
  $("count").textContent = last.length === INDEX.length && !words.length
    ? `${INDEX.length} records. Type to search.` : `${last.length} found`;
  $("results").innerHTML = list.map((r, i) => `<li><details data-i="${i}"><summary>
      <span class="tag ${r.t}">${esc(TYPES[r.t].replace(/s$/, ""))}</span>
      <span class="title">${hi(r.title, words)} ${r.h ? `<code class="h">${hi(r.h, words)}</code>` : ""}</span>
      <span class="sub">${hi(r.sub, words)}</span></summary><div class="body"></div></details></li>`).join("");
  $("more").hidden = last.length <= shown;
}

const statusClass = (s) => (/^works/.test(s) ? "st-works" : /^fixed/.test(s) ? "st-fixed" : /taken out|not right/.test(s) ? "st-out" : "");
const code = (h) => (h ? `<code class="h" title="Click to copy">${esc(h)}</code>` : "");

async function details(el, r) {
  const body = el.querySelector(".body");
  if (body.dataset.done) return;
  body.dataset.done = 1;
  if (r.t === "name") {
    body.innerHTML = `<p>${esc(r.text)}</p><p class="sub">${esc(r.sub)}</p>`;
  } else if (r.t === "colour") {
    body.innerHTML = `<p>${esc(r.text)}</p>`;
  } else if (r.t === "copy") {
    body.innerHTML = "<p>Loading parts…</p>";
    COPIES = COPIES || (await json("data/street-copies.json")).copies;
    const c = COPIES.find((x) => x.id === r.id);
    body.innerHTML = `<p>${esc(c.department)} · ${esc(c.vehicle)} (<code>${esc(c.model || "?")}</code>, model ${code(c.model_hash)}) ·
        kit ${code(c.kit)} · ${c.parts.length} parts</p>${c.note ? `<p>${esc(c.note)}</p>` : ""}
      <p class="sub">For SixM's <code>car.fit()</code>: <code class="mono">${esc(c.parts.map((p) => p.slot + ":" + p.item).join(",")).slice(0, 120)}…</code>
        (<a href="#" data-copy="${c.id}">copy all</a>)</p>
      <table><tr><th>Slot</th><th>Slot name</th><th>Item</th><th>Item name</th></tr>${c.parts.map((p) =>
        `<tr><td>${code(p.slot)}</td><td class="n">${esc(p.slot_name || "")}</td><td>${code(p.item)}</td><td class="n">${esc(p.item_name || "")}</td></tr>`).join("")}</table>`;
  } else if (r.t === "review") {
    REVIEW = REVIEW || (await json("data/police-presets-in-sixm.json")).results;
    const x = REVIEW[r.ri];
    body.innerHTML = `<p>Tested as: ${esc(x.tested_as)}. Tester said <b>${esc(x.verdict)}</b>; now:
        <b class="${statusClass(x.status)}">${esc(x.status)}</b>.</p>
      ${x.notes ? `<p>${esc(x.notes)}</p>` : ""}
      <p class="sub">${x.preset ? "Preset " + code(x.preset) + " · " : ""}${x.model_hash ? "model " + code(x.model_hash) : ""}</p>`;
  }
}

document.addEventListener("click", async (e) => {
  const t = e.target;
  if (t.closest("#types button")) { type = t.closest("button").dataset.t; search(); return; }
  if (t.matches("code.h")) { navigator.clipboard?.writeText(t.textContent); t.title = "Copied"; return; }
  if (t.dataset.copy) {
    e.preventDefault();
    const c = COPIES.find((x) => x.id === +t.dataset.copy);
    await navigator.clipboard?.writeText(c.parts.map((p) => p.slot + ":" + p.item).join(","));
    t.textContent = "copied";
  }
});
document.addEventListener("toggle", (e) => {
  const d = e.target;
  if (d.tagName === "DETAILS" && d.open) details(d, last[+d.dataset.i]);
}, true);
$("more").addEventListener("click", () => { shown += PAGE; draw($("q").value.trim().toLowerCase().split(/\s+/).filter(Boolean)); });
let timer;
$("q").addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(search, 120); });
window.addEventListener("hashchange", () => { readHash(); search(); });

(async () => {
  try {
    const idx = await json("data/search-index.json");
    let ri = 0;
    INDEX = idx.map((r) => {
      const x = Object.assign({}, r, { hay: [r.h, r.title, r.sub, r.text].join(" ").toLowerCase(), lt: r.title.toLowerCase() });
      if (r.t === "review") x.ri = ri++;
      return x;
    });
    NAMES = new Map(idx.filter((r) => r.t === "name").map((r) => [r.h, r.title]));
    readHash();
    search();
  } catch (err) {
    $("count").textContent = "Couldn't load the data (" + err.message + "). Open this page from GitHub Pages or a local web server, not as a file.";
  }
})();
