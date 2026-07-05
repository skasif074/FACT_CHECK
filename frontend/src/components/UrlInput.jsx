import { useState } from "react"
import { Search } from "lucide-react"

export default function UrlInput({ onAnalyze, loading }) {
  const [url, setUrl] = useState("")

  const handleSubmit = () => {
    if (url.trim()) onAnalyze(url.trim())
  }

  return (
    <div style={{
      background: "#1e2130",
      border: "1px solid #2d3148",
      borderRadius: 16,
      padding: "1.5rem",
      marginBottom: "1.5rem"
    }}>
      <div style={{ display: "flex", gap: 8, marginBottom: 12 }}>
        {[["YT", "#ff6b6b", "#ff000033"], ["Instagram", "#f472b6", "#e1306c33"], ["Facebook", "#60a5fa", "#1877f233"]].map(([label, color, bg]) => (
          <span key={label} style={{
            fontSize: 11, fontWeight: 600, padding: "3px 10px",
            borderRadius: 99, background: bg, color,
            border: `1px solid ${color}44`
          }}>{label}</span>
        ))}
      </div>

      <div style={{ display: "flex", gap: 10 }}>
        <input
          type="text"
          value={url}
          onChange={e => setUrl(e.target.value)}
          onKeyDown={e => e.key === "Enter" && handleSubmit()}
          placeholder="Paste video URL here..."
          style={{
            flex: 1,
            background: "#0b0d14",
            border: "1px solid #2d3148",
            borderRadius: 10,
            padding: "0.75rem 1rem",
            color: "#f1f5f9",
            fontSize: "0.95rem",
            outline: "none"
          }}
        />
        <button
          onClick={handleSubmit}
          disabled={loading || !url.trim()}
          style={{
            background: loading ? "#2d3148" : "#6ee7b7",
            color: loading ? "#64748b" : "#0b0d14",
            border: "none",
            borderRadius: 10,
            padding: "0.75rem 1.25rem",
            fontWeight: 700,
            fontSize: "0.95rem",
            cursor: loading ? "not-allowed" : "pointer",
            display: "flex",
            alignItems: "center",
            gap: 6,
            transition: "all 0.2s"
          }}
        >
          <Search size={16} />
          {loading ? "Analyzing..." : "Analyze"}
        </button>
      </div>

      <p style={{ color: "#334155", fontSize: "0.78rem", marginTop: 10 }}>
        Works with YouTube, Instagram Reels, and Facebook videos
      </p>
    </div>
  )
}