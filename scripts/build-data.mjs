#!/usr/bin/env node
/**
 * Build the final program dataset from raw source files.
 *
 * Pipeline: read data/sources/*.json -> normalize -> dedupe -> geocode -> data/programs.json
 *
 * Geocoding strategy:
 *   1. Cache first (data/geocode-cache.json) — an address is never geocoded twice.
 *   2. OpenStreetMap Nominatim (https://nominatim.openstreetmap.org), throttled to
 *      1 request/second with a descriptive User-Agent, per the usage policy:
 *      https://operations.osmfoundation.org/policies/nominatim/
 *   3. Fallback: ZIP-code centroid from the offline `zipcodes` npm package, with a
 *      small deterministic jitter so co-located pins don't stack exactly. Records
 *      geocoded this way get geocodePrecision: "zip".
 *   Addresses that fail all strategies are logged to data/geocode-failures.json and
 *   skipped (they get no coordinates and are excluded from programs.json).
 *
 * Flags:
 *   --no-network   skip Nominatim, use cache + ZIP centroids only
 *   --geocode      force re-check of zip-precision records against Nominatim
 */
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const zipcodes = require("zipcodes");

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SOURCES_DIR = path.join(ROOT, "data", "sources");
const CACHE_FILE = path.join(ROOT, "data", "geocode-cache.json");
const FAILURES_FILE = path.join(ROOT, "data", "geocode-failures.json");
const OUT_FILE = path.join(ROOT, "data", "programs.json");

const NO_NETWORK = process.argv.includes("--no-network");
const FORCE_GEOCODE = process.argv.includes("--geocode");
const USER_AGENT =
  "MA-OST-Map/1.0 (out-of-school-time program map for Massachusetts; https://github.com/mapasost/ostmap)";

// ---------------------------------------------------------------------------
// Load raw sources
// ---------------------------------------------------------------------------
const rawPrograms = [];
for (const file of readdirSync(SOURCES_DIR).filter((f) => f.endsWith(".json"))) {
  const doc = JSON.parse(readFileSync(path.join(SOURCES_DIR, file), "utf8"));
  for (const p of doc.programs ?? []) {
    rawPrograms.push({ ...p, _sourceFile: file });
  }
}
console.log(`Loaded ${rawPrograms.length} raw records from ${SOURCES_DIR}`);

// ---------------------------------------------------------------------------
// Normalize + dedupe (same org + same address/zip appearing in multiple sources)
// ---------------------------------------------------------------------------
const norm = (s) =>
  (s ?? "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .replace(/\b(street|st|avenue|ave|road|rd|drive|dr|boulevard|blvd|lane|ln|court|ct|parkway|pkwy)\b/g, "")
    .replace(/\s+/g, " ")
    .trim();

const seen = new Map();
const programs = [];
for (const p of rawPrograms) {
  const key = p.address
    ? `${norm(p.org)}|${norm(p.address)}|${p.zip ?? ""}`
    : `${norm(p.org)}|${norm(p.name)}|${p.zip ?? ""}`;
  if (seen.has(key)) {
    console.log(`  dedupe: dropping "${p.name}" (${p._sourceFile}) — duplicate of entry from ${seen.get(key)}`);
    continue;
  }
  seen.set(key, p._sourceFile);
  const id = `${norm(p.org)}-${norm(p.name)}-${p.zip ?? ""}`
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .slice(0, 100);
  programs.push({
    id,
    name: p.name,
    org: p.org,
    address: p.address ?? null,
    city: p.city,
    zip: p.zip ?? null,
    state: "MA",
    grades: p.grades ?? null,
    gradeMin: p.gradeMin ?? null,
    gradeMax: p.gradeMax ?? null,
    types: p.types ?? [],
    category: p.category ?? "ost",
    schedule: p.schedule ?? null,
    cost: p.cost ?? null,
    phone: p.phone ?? null,
    website: p.website ?? null,
    sourceUrl: p.sourceUrl ?? null,
    retrievedAt: p.retrievedAt ?? null,
    notes: p.notes ?? null,
  });
}
console.log(`${programs.length} unique programs after dedupe`);

// ---------------------------------------------------------------------------
// Geocode
// ---------------------------------------------------------------------------
const cache = existsSync(CACHE_FILE) ? JSON.parse(readFileSync(CACHE_FILE, "utf8")) : {};
const failures = [];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function cacheKey(p) {
  return p.address
    ? `${p.address}, ${p.city}, MA ${p.zip ?? ""}`.trim()
    : `${p.city}, MA ${p.zip ?? ""}`.trim();
}

async function nominatim(query) {
  const url =
    "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&countrycodes=us&q=" +
    encodeURIComponent(query);
  const res = await fetch(url, { headers: { "User-Agent": USER_AGENT } });
  if (!res.ok) throw new Error(`Nominatim HTTP ${res.status}`);
  const data = await res.json();
  if (!Array.isArray(data) || data.length === 0) return null;
  return { lat: Number(data[0].lat), lng: Number(data[0].lon) };
}

// Deterministic jitter (~±350m) so programs sharing a ZIP centroid don't stack.
function jitter(id) {
  let h = 0;
  for (const c of id) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  const a = ((h % 1000) / 1000 - 0.5) * 0.008;
  const b = (((h >> 10) % 1000) / 1000 - 0.5) * 0.008;
  return [a, b];
}

function zipFallback(p) {
  const z = p.zip ? zipcodes.lookup(p.zip) : null;
  if (z && z.state === "MA") {
    const [ja, jb] = jitter(p.id);
    return { lat: z.latitude + ja, lng: z.longitude + jb, precision: "zip" };
  }
  return null;
}

let nominatimAvailable = !NO_NETWORK;
let geocoded = 0;
let fromCache = 0;
let fromZip = 0;

for (const p of programs) {
  const key = cacheKey(p);
  let hit = cache[key];

  const shouldQueryNominatim =
    nominatimAvailable && (!hit || (FORCE_GEOCODE && hit.precision === "zip"));

  if (shouldQueryNominatim) {
    try {
      const q = p.address ? `${p.address}, ${p.city}, Massachusetts ${p.zip ?? ""}` : `${p.city}, Massachusetts ${p.zip ?? ""}`;
      const result = await nominatim(q);
      await sleep(1100); // Nominatim usage policy: max 1 req/sec
      if (result) {
        hit = { ...result, precision: p.address ? "address" : "city" };
        cache[key] = hit;
        geocoded++;
      }
    } catch (err) {
      console.warn(`  Nominatim unavailable (${err.message}); switching to ZIP-centroid fallback.`);
      nominatimAvailable = false;
    }
  } else if (hit) {
    fromCache++;
  }

  if (!hit) {
    hit = zipFallback(p);
    if (hit) {
      cache[key] = hit;
      fromZip++;
    }
  }

  if (hit) {
    p.lat = Math.round(hit.lat * 1e6) / 1e6;
    p.lng = Math.round(hit.lng * 1e6) / 1e6;
    p.geocodePrecision = hit.precision;
  } else {
    failures.push({ id: p.id, name: p.name, address: p.address, city: p.city, zip: p.zip });
  }
}

const final = programs.filter((p) => p.lat != null);
writeFileSync(CACHE_FILE, JSON.stringify(cache, null, 1));
writeFileSync(FAILURES_FILE, JSON.stringify(failures, null, 2));
writeFileSync(
  OUT_FILE,
  JSON.stringify(
    {
      generatedAt: new Date().toISOString(),
      count: final.length,
      precision: {
        address: final.filter((p) => p.geocodePrecision === "address").length,
        city: final.filter((p) => p.geocodePrecision === "city").length,
        zip: final.filter((p) => p.geocodePrecision === "zip").length,
      },
      programs: final,
    },
    null,
    1
  )
);

console.log(`Geocoding: ${geocoded} via Nominatim, ${fromCache} from cache, ${fromZip} via ZIP centroid, ${failures.length} failed`);
console.log(`Wrote ${final.length} programs to ${OUT_FILE}`);
if (failures.length) console.log(`Failures logged to ${FAILURES_FILE}`);
