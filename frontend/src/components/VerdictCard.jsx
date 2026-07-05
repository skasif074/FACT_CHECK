import ScoreRing from "./ScoreRing"

const COLORS = {
  green:  { bg: "#6ee7b722", text: "#6ee7b7", border: "#6ee7b744" },
  yellow: { bg: "#fbbf2422", text: "#fbbf24",  border: "#fbbf2444" },
  red:    { bg: "#f8717122", text: "#f87171",  border: "#f8717144" },
}

const DESCS = {
  "LIKELY TRUE": "Multiple trusted sources back the claims in this video.",
  "UNVERIFIED":  "Some claims could not be confirmed by trusted sources.",
  "LIKELY FALSE": "Claims in this video lack support from credible sources.",
}

export default function VerdictCard({ score, verdict }) {
  const colorKey = score >= 75 ? "green" : score >= 45 ? "yellow" : "red"
  const c = COLORS[colorKey]

  return (
    <div style={{
      background: "#1e2130",
      border: "1px solid #2d3148",
      borderRadius: 16,
      padding: "1.75rem",
      display: "flex",
      alignItems: "center",
      gap: "2rem",
      marginBottom: "1.25rem"
    }}>
      <ScoreRing score={score} />
      <div>
        <div style={{
          display: "inline-block",
          background: c.bg, color: c.text,
          border: `1px solid ${c.border}`,
          borderRadius: 99,
          fontSize: "0.82rem", fontWeight: 700,
          padding: "5px 14px", letterSpacing: "0.05em",
          marginBottom: 10
        }}>{verdict}</div>
        <p style={{ color: "#94a3b8", fontSize: "0.88rem", lineHeight: 1.6 }}>
          {DESCS[verdict]}
        </p>
      </div>
    </div>
  )
}