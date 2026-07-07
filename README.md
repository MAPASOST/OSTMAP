# Massachusetts OST Program Map

An interactive map of **out-of-school-time (OST) youth programs** — before-school,
after-school, and summer programs serving grades K-12 — across Massachusetts.

Built with Next.js (App Router) + Leaflet/OpenStreetMap, deployable on Vercel with
zero configuration and no environment variables or API keys.

## What's in the dataset

`data/programs.json` currently contains **243 programs** covering every region of
the state: Greater Boston, MetroWest, Worcester/Central MA, the Pioneer Valley,
the Berkshires, the Merrimack Valley, the North Shore, the South Shore,
Southeastern MA, and Cape Cod & the Islands.

Major provider networks covered:

- **YMCAs** — every MA YMCA association's branches (Greater Boston, Central MA,
  Old Colony, North Shore, Metro North, Merrimack Valley, Greater Lowell, South
  Shore, Cape Cod, Southcoast, MetroWest, Hockomock, West Suburban, Attleboro
  Norton, Greater Springfield, Holyoke, Westfield, Hampshire Regional,
  Greenfield, Berkshire Family, Martha's Vineyard, Malden)
- **Boys & Girls Clubs** — ~40 clubhouses statewide via the Massachusetts
  Alliance of Boys & Girls Clubs directory
- **Boston Centers for Youth & Families (BCYF)** — 26 city-run community centers
- **Girls Inc.** affiliates (Worcester, Lynn, Holyoke, Lowell, Pittsfield, Taunton)
- **Mass Audubon** summer nature day camps (13 sanctuaries)
- **DESE 21st CCLC** district grantee programs (14 districts, umbrella entries)
- Dozens of independent community organizations (West End House, Hyde Square
  Task Force, East End House, UTEC, Raw Art Works, Friendly House, Dunbar
  Community Center, Camp Harbor View, and many more)

Each record includes: program name, operating organization, address, city, ZIP,
grades served (human-readable + numeric min/max), program type
(`before` / `after` / `summer`, can be multiple), category (`ost` or `other`),
rough schedule, cost notes, phone (where captured), website, source URL, and
retrieval date. The TypeScript schema is in [`lib/types.ts`](lib/types.ts).

Programs that are youth-serving but not core K-12 OST (early education,
teen-workforce programs, young-adult programs) are tagged `category: "other"`
and hidden by default in the app — a checkbox turns them on.

## How the data was collected

**Important context:** this project was built in a sandboxed environment whose
network policy blocked direct page fetching (HTTP requests to arbitrary hosts,
including `nominatim.openstreetmap.org`, were rejected by an egress proxy) but
allowed web *search*. The dataset was therefore compiled on 2026-07-07 by:

1. Running targeted web searches against provider directories (YMCA association
   location pages, the Mass Alliance of Boys & Girls Clubs club finder,
   boston.gov BCYF pages, individual organization sites) and extracting names,
   addresses, and phone numbers from the search results — most street addresses
   in the dataset were verified this way.
2. Filling remaining fields (typical grade ranges, schedules, cost model) from
   the provider network's standard program model, and leaving the street address
   `null` where it could not be verified (those records geocode at ZIP level).

Every record carries a `sourceUrl` and `retrievedAt` date. **Treat program
details as a starting point, not ground truth — always confirm with the
program directly before relying on hours, cost, or enrollment info.**

### Sources skipped, and why

- **doe.mass.edu (DESE)** — the detailed 21st CCLC FY grantee/site spreadsheets
  could not be fetched (site returned 403 to automated access from this
  environment). District grantees are included as umbrella entries at the
  district office instead of one entry per school site.
- **Mass 211 / United Way resource directories** — search-driven databases with
  no crawlable listing pages; not accessible without fetching.
- **massafterschool.org (MAP)** — member directory pages returned 403 to
  automated access.
- Any site that couldn't be reached was represented, where possible, from its
  organization's information as surfaced in public search results instead.

### Known gaps

- **School-based programs are underrepresented.** Districts and multi-site
  providers (For Kids Only Afterschool, South Shore Stars, Cambridge DHSP
  community schools, Recreation Worcester, 21st CCLC districts) appear as a
  single umbrella entry at their main office rather than one pin per school.
- **Municipal parks & recreation** afterschool/camp programs are included for
  only a handful of towns; most of the state's ~350 municipalities are not
  individually represented.
- Small/rural towns, private extended-day programs, and faith-based programs
  have thin coverage.
- Phone numbers were captured only where they appeared in verified sources.

## Geocoding

`scripts/build-data.mjs` geocodes in three tiers:

1. **Cache** (`data/geocode-cache.json`) — no address is ever geocoded twice.
2. **OpenStreetMap Nominatim** — throttled to 1 request/second with a
   descriptive User-Agent, per the
   [Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/).
3. **ZIP-centroid fallback** — the offline [`zipcodes`](https://www.npmjs.com/package/zipcodes)
   npm package (GeoNames-derived), plus a small deterministic jitter (~±350 m)
   so co-located pins don't stack.

Because Nominatim was unreachable from the build environment (see above),
**the current dataset is geocoded entirely at ZIP-centroid precision**. Each
record's `geocodePrecision` field says how it was placed, and the app's popups
say "Pin is approximate" for non-address-level records. Addresses that fail all
tiers are logged to `data/geocode-failures.json` and skipped rather than
blocking the run.

## Re-running / expanding the dataset

```bash
npm install

# Rebuild programs.json from data/sources/*.json
# (tries Nominatim first; falls back to ZIP centroids automatically)
npm run data:build

# Re-check ZIP-precision records against Nominatim to upgrade them
# to street-level pins (run this from a machine with open internet)
npm run data:geocode

# Offline mode: cache + ZIP centroids only
node scripts/build-data.mjs --no-network
```

To add programs, drop records into any file in `data/sources/` (or add a new
`*.json` file with a top-level `programs` array — see existing files for the
shape) and re-run `npm run data:build`. The pipeline dedupes by
organization + address + ZIP, so re-listing an existing program from a second
source is safe.

## Running the app

```bash
npm install
npm run dev    # http://localhost:3000
npm run build && npm start   # production
```

## Deploying

The app is a fully static Next.js build with no environment variables:

```bash
vercel deploy --prod
```

## App features

- Leaflet map with OpenStreetMap tiles and marker clustering
- Click a pin for program details (org, address, grades, type, schedule, cost,
  website link) with a data-precision disclaimer
- Filters: program type (before/after/summer), grade (Pre-K through 12),
  free-text search across name/org/city/ZIP, and an opt-in toggle for
  non-OST (`other`) youth programs
- Responsive layout (collapsible filter panel on mobile)

## Repo layout

```
app/                  Next.js App Router pages
components/           AppShell (filters/state) and MapView (Leaflet)
lib/types.ts          Program record schema
data/sources/*.json   Raw compiled source records (edit these)
data/programs.json    Generated dataset served by the app
data/geocode-cache.json    Geocode cache (committed so re-runs are cheap)
data/geocode-failures.json Addresses that failed to geocode
scripts/build-data.mjs     Merge + dedupe + geocode pipeline
```

## Assumptions made

- Y/BGC/BCYF-style branches were entered as one program per site with the
  network's typical OST offering (school-age care + summer camp) rather than
  enumerating every named sub-program.
- Typical grade ranges (e.g., K-8 for YMCA school-age care, 1-12 for Boys &
  Girls Clubs) were used where the site did not state exact grades.
- "Free or low cost" / "sliding scale" cost notes reflect the organization's
  published model, not a fee schedule.
- Programs serving ages rather than grades were mapped to approximate grade
  ranges (age 5 ≈ K, age 18 ≈ grade 12).
