// The AIO Downloader mark (assets/brand/logo-mark*.svg): three download streams that merge
// into one arrow. Same geometry as assets/brand/_build/build_brand.py.
const SIDES = ["M19 10.5C19 22.5 32 21 32 31.5", "M45 10.5C45 22.5 32 21 32 31.5"];
const MAIN = ["M32 10.5V44", "M22.5 35L32 44.5 41.5 35", "M17 53H47"];

/** The mark. `glass="white"` for dark or brand tiles, `"indigo"` (the accent colour) works anywhere. */
export function LogoMark({ size = 22, glass = "white" }: { size?: number; glass?: "white" | "indigo" }) {
  const stroke = glass === "white" ? "#fff" : "var(--accent)";
  return (
    <svg width={size} height={size} viewBox="0 0 64 64" fill="none" aria-hidden="true" className="logo-mark">
      <g strokeWidth={size < 24 ? 6 : 5.2} strokeLinecap="round" strokeLinejoin="round">
        {SIDES.map((d) => (
          <path key={d} d={d} stroke={stroke} strokeOpacity={0.6} />
        ))}
        {MAIN.map((d) => (
          <path key={d} d={d} stroke={stroke} />
        ))}
      </g>
    </svg>
  );
}

/** Mark on the rounded indigo brand tile (reads the same in both themes). */
export function BrandTile({ size = 28 }: { size?: number }) {
  return (
    <span className="brand-tile" style={{ width: size, height: size, borderRadius: size * 0.27 }}>
      <LogoMark size={Math.round(size * 0.72)} />
    </span>
  );
}
