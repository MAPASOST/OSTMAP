"use client";

import { useMemo, useState } from "react";
import dynamic from "next/dynamic";
import type { Program, ProgramType } from "@/lib/types";

const MapView = dynamic(() => import("./MapView"), {
  ssr: false,
  loading: () => (
    <div style={{ display: "grid", placeItems: "center", height: "100%" }}>
      Loading map…
    </div>
  ),
});

const GRADE_OPTIONS: { value: string; label: string; num: number }[] = [
  { value: "pk", label: "Pre-K", num: -1 },
  { value: "k", label: "Kindergarten", num: 0 },
  ...Array.from({ length: 12 }, (_, i) => ({
    value: String(i + 1),
    label: `Grade ${i + 1}`,
    num: i + 1,
  })),
];

export default function AppShell({
  programs,
  generatedAt,
}: {
  programs: Program[];
  generatedAt: string;
}) {
  const [query, setQuery] = useState("");
  const [types, setTypes] = useState<Record<ProgramType, boolean>>({
    before: true,
    after: true,
    summer: true,
  });
  const [grade, setGrade] = useState("any");
  const [includeOther, setIncludeOther] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    const activeTypes = (Object.keys(types) as ProgramType[]).filter((t) => types[t]);
    const gradeNum = GRADE_OPTIONS.find((g) => g.value === grade)?.num;

    return programs.filter((p) => {
      if (!includeOther && p.category === "other") return false;
      // Type filter: program must run in at least one selected slot.
      // "other" category records may have no types; when included, let them pass.
      if (p.types.length > 0 && !p.types.some((t) => activeTypes.includes(t))) return false;
      if (gradeNum !== undefined) {
        if (p.gradeMin == null || p.gradeMax == null) return false;
        if (gradeNum < p.gradeMin || gradeNum > p.gradeMax) return false;
      }
      if (q) {
        const hay = `${p.name} ${p.org} ${p.city} ${p.zip ?? ""}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [programs, query, types, grade, includeOther]);

  const toggleType = (t: ProgramType) =>
    setTypes((prev) => ({ ...prev, [t]: !prev[t] }));

  return (
    <div className="app">
      <header className="header">
        <h1>Massachusetts OST Program Map</h1>
        <span className="subtitle">
          Before-school, after-school &amp; summer programs for K-12 youth
        </span>
        <button
          className="mobile-toggle"
          onClick={() => setSidebarOpen((v) => !v)}
          aria-expanded={sidebarOpen}
        >
          {sidebarOpen ? "Hide filters" : "Filters"}
        </button>
      </header>
      <div className="main">
        <aside className={`sidebar${sidebarOpen ? "" : " collapsed"}`}>
          <div className="field">
            <label htmlFor="search">Search</label>
            <input
              id="search"
              className="search-input"
              type="search"
              placeholder="Program, organization, city, or ZIP…"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </div>

          <div className="field">
            <label>Program type</label>
            <div className="checks">
              <label>
                <input
                  type="checkbox"
                  checked={types.before}
                  onChange={() => toggleType("before")}
                />
                <span className="type-chip chip-before">Before school</span>
              </label>
              <label>
                <input
                  type="checkbox"
                  checked={types.after}
                  onChange={() => toggleType("after")}
                />
                <span className="type-chip chip-after">After school</span>
              </label>
              <label>
                <input
                  type="checkbox"
                  checked={types.summer}
                  onChange={() => toggleType("summer")}
                />
                <span className="type-chip chip-summer">Summer</span>
              </label>
            </div>
          </div>

          <div className="field">
            <label htmlFor="grade">Grade</label>
            <select
              id="grade"
              className="select"
              value={grade}
              onChange={(e) => setGrade(e.target.value)}
            >
              <option value="any">Any grade</option>
              {GRADE_OPTIONS.map((g) => (
                <option key={g.value} value={g.value}>
                  {g.label}
                </option>
              ))}
            </select>
          </div>

          <div className="field">
            <div className="checks">
              <label>
                <input
                  type="checkbox"
                  checked={includeOther}
                  onChange={() => setIncludeOther((v) => !v)}
                />
                Include non-OST youth programs{" "}
                <span className="type-chip chip-other">other</span>
              </label>
            </div>
          </div>

          <p className="count-note">
            Showing <strong>{filtered.length}</strong> of {programs.length}{" "}
            programs
          </p>

          <p className="footer-note">
            Compiled from public organization websites and directories
            (dataset generated {generatedAt.slice(0, 10)}). Pin locations are
            approximate (ZIP-level for most records) — always confirm details
            with the program before visiting. See the{" "}
            <a
              href="https://github.com/mapasost/ostmap"
              target="_blank"
              rel="noreferrer"
            >
              project README
            </a>{" "}
            for methodology and known gaps.
          </p>
        </aside>
        <div className="map-wrap">
          <MapView programs={filtered} />
        </div>
      </div>
    </div>
  );
}
