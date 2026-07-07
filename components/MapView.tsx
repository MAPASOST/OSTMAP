"use client";

import { useEffect, useRef } from "react";
import L from "leaflet";
import "leaflet.markercluster";
import "leaflet/dist/leaflet.css";
import "leaflet.markercluster/dist/MarkerCluster.css";
import "leaflet.markercluster/dist/MarkerCluster.Default.css";
import type { Program, ProgramType } from "@/lib/types";

const MA_CENTER: L.LatLngTuple = [42.26, -71.8];
const MA_ZOOM = 8;

const TYPE_LABELS: Record<ProgramType, string> = {
  before: "Before school",
  after: "After school",
  summer: "Summer",
};

const TYPE_COLORS: Record<ProgramType, string> = {
  before: "#8a5cf6",
  after: "#1266d8",
  summer: "#e08b00",
};

function esc(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function markerColor(p: Program): string {
  if (p.category === "other") return "#6b7280";
  if (p.types.includes("after")) return TYPE_COLORS.after;
  if (p.types.includes("summer")) return TYPE_COLORS.summer;
  if (p.types.includes("before")) return TYPE_COLORS.before;
  return "#6b7280";
}

function popupHtml(p: Program): string {
  const chips = p.types
    .map(
      (t) =>
        `<span class="type-chip chip-${t}">${esc(TYPE_LABELS[t])}</span>`
    )
    .join("");
  const otherChip =
    p.category === "other"
      ? `<span class="type-chip chip-other">other</span>`
      : "";
  const addr = [p.address, `${p.city}, MA${p.zip ? " " + p.zip : ""}`]
    .filter(Boolean)
    .join(", ");

  const rows: string[] = [];
  if (p.grades) rows.push(`<dt>Grades</dt><dd>${esc(p.grades)}</dd>`);
  if (p.schedule) rows.push(`<dt>Schedule</dt><dd>${esc(p.schedule)}</dd>`);
  if (p.cost) rows.push(`<dt>Cost</dt><dd>${esc(p.cost)}</dd>`);
  if (p.phone) rows.push(`<dt>Phone</dt><dd>${esc(p.phone)}</dd>`);
  if (p.website)
    rows.push(
      `<dt>Website</dt><dd><a href="${esc(p.website)}" target="_blank" rel="noreferrer">${esc(
        p.website.replace(/^https?:\/\//, "").replace(/\/$/, "")
      )}</a></dd>`
    );

  const precisionNote =
    p.geocodePrecision === "address"
      ? ""
      : `<div class="precision-note">Pin is approximate (${
          p.geocodePrecision === "zip" ? "ZIP-code area" : "city"
        } level).</div>`;

  return `<div class="popup-card">
    <h3>${esc(p.name)}</h3>
    <div class="org">${esc(p.org)}</div>
    <div>${chips}${otherChip}</div>
    <dl>
      <dt>Location</dt><dd>${esc(addr)}</dd>
      ${rows.join("\n")}
    </dl>
    ${precisionNote}
  </div>`;
}

export default function MapView({ programs }: { programs: Program[] }) {
  const containerRef = useRef<HTMLDivElement>(null);
  const mapRef = useRef<L.Map | null>(null);
  const clusterRef = useRef<L.MarkerClusterGroup | null>(null);

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return;
    const map = L.map(containerRef.current, {
      center: MA_CENTER,
      zoom: MA_ZOOM,
      scrollWheelZoom: true,
    });
    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19,
      attribution:
        '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);
    const cluster = L.markerClusterGroup({
      showCoverageOnHover: false,
      maxClusterRadius: 46,
    });
    map.addLayer(cluster);
    mapRef.current = map;
    clusterRef.current = cluster;
    return () => {
      map.remove();
      mapRef.current = null;
      clusterRef.current = null;
    };
  }, []);

  useEffect(() => {
    const cluster = clusterRef.current;
    if (!cluster) return;
    cluster.clearLayers();
    const markers = programs.map((p) => {
      const color = markerColor(p);
      const icon = L.divIcon({
        className: "",
        html: `<div style="width:14px;height:14px;border-radius:50%;background:${color};border:2px solid #fff;box-shadow:0 0 3px rgba(0,0,0,.45)"></div>`,
        iconSize: [14, 14],
        iconAnchor: [7, 7],
      });
      const m = L.marker([p.lat, p.lng], { icon, title: p.name });
      m.bindPopup(popupHtml(p), { maxWidth: 300 });
      return m;
    });
    cluster.addLayers(markers);
  }, [programs]);

  return <div ref={containerRef} style={{ height: "100%", width: "100%" }} />;
}
