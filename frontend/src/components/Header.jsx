export default function Header() {
  return (
    <header style={{
      textAlign: "center",
      padding: "2.5rem 0 1.5rem"
    }}>
      <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 10, marginBottom: 8 }}>
        <span style={{ fontSize: "1.8rem", color: "#6ee7b7" }}>⟨✓⟩</span>
        <span style={{ fontSize: "1.8rem", fontWeight: 700, color: "#f8fafc", letterSpacing: "-0.5px" }}>FactLens</span>
      </div>
      <p style={{ color: "#64748b", fontSize: "0.95rem" }}>Paste a video link. We'll find the truth.</p>
    </header>
  )
}