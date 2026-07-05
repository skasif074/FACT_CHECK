const COLORS = {
  green:  { bg: "#6ee7b722", text: "#6ee7b7" },
  yellow: { bg: "#fbbf2422", text: "#fbbf24" },
  red:    { bg: "#f8717122", text: "#f87171" },
}

export default function ClaimCard({ claim }) {
  const colorKey = claim.score >= 75 ? "green" : claim.score >= 45 ? "yellow" : "red"
  const c = COLORS[colorKey]

  return (
    <div style={{
      background: "#1e2130",
      border: "1px solid #2d3148",
      borderRadius: 12,
      padding: "1rem 1.25rem",
      marginBottom: "0.75rem"
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8 }}>
        <span style={{
          background: c.bg, color: c.text,
          borderRadius: 99, fontSize: "0.78rem",
          fontWeight: 700, padding: "3px 10px"
        }}>{claim.score}%</span>
        <span style={{ fontSize: "0.75rem", color: "#475569" }}>{claim.verdict}</span>
      </div>

      <p style={{ color: "#e2e8f0", fontSize: "0.88rem", lineHeight: 1.6, marginBottom: 8 }}>
        {claim.claim}
      </p>

      {claim.sources?.slice(0, 3).map((s, i) => (
        <a key={i} href={s.link} target="_blank" rel="noreferrer" style={{
          display: "block",
          fontSize: "0.76rem",
          color: s.trusted ? "#6ee7b7" : "#60a5fa",
          textDecoration: "none",
          whiteSpace: "nowrap",
          overflow: "hidden",
          textOverflow: "ellipsis",
          marginTop: 3
        }}>
          {s.trusted ? "✓ " : ""}{s.title || s.link}
        </a>
      ))}
    </div>
  )
}