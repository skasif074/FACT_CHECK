export default function ScoreRing({ score }) {
  const circumference = 314
  const offset = circumference - (score / 100) * circumference
  const color = score >= 75 ? "#6ee7b7" : score >= 45 ? "#fbbf24" : "#f87171"

  return (
    <div style={{ position: "relative", width: 120, height: 120, flexShrink: 0 }}>
      <svg viewBox="0 0 120 120" width="120" height="120">
        <circle cx="60" cy="60" r="50" fill="none" stroke="#1e2130" strokeWidth="10" />
        <circle
          cx="60" cy="60" r="50" fill="none"
          stroke={color} strokeWidth="10"
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          strokeLinecap="round"
          transform="rotate(-90 60 60)"
          style={{ transition: "stroke-dashoffset 1s ease" }}
        />
      </svg>
      <div style={{
        position: "absolute", top: "50%", left: "50%",
        transform: "translate(-50%, -50%)", textAlign: "center"
      }}>
        <div style={{ fontSize: "1.8rem", fontWeight: 700, color: "#f8fafc" }}>{score}</div>
        <div style={{ fontSize: "0.65rem", color: "#475569" }}>/ 100</div>
      </div>
    </div>
  )
}