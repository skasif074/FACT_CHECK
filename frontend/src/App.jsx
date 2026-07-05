import { useState } from "react"
import Header from "./components/Header"
import UrlInput from "./components/UrlInput"
import Pipeline from "./components/Pipeline"
import VerdictCard from "./components/VerdictCard"
import ClaimCard from "./components/ClaimCard"

const API = "http://127.0.0.1:8000"

export default function App() {
  const [loading, setLoading] = useState(false)
  const [pipelineStep, setPipelineStep] = useState(0)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  async function analyze(url) {
    setLoading(true)
    setResult(null)
    setError(null)
    setPipelineStep(1)

    const interval = setInterval(() => {
      setPipelineStep(prev => prev < 5 ? prev + 1 : prev)
    }, 2500)

    try {
      const res = await fetch(`${API}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url })
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || "Server error")
      setPipelineStep(6)
      setResult(data)
    } catch (err) {
      setError(err.message)
      setPipelineStep(0)
    } finally {
      clearInterval(interval)
      setLoading(false)
    }
  }

  return (
    <div style={{
      maxWidth: 720,
      margin: "0 auto",
      padding: "0 1rem 3rem",
      width: "100%"
    }}>
      <Header />
      <UrlInput onAnalyze={analyze} loading={loading} />

      {loading && <Pipeline currentStep={pipelineStep} />}

      {error && (
        <div style={{
          background: "#f8717122",
          border: "1px solid #f8717144",
          borderRadius: 12,
          padding: "1rem 1.25rem",
          color: "#f87171",
          fontSize: "0.88rem",
          marginBottom: "1.25rem",
          lineHeight: 1.6,
          wordBreak: "break-word"
        }}>
          ⚠ {error}
        </div>
      )}

      {result && (
        <>
          <VerdictCard score={result.overall_score} verdict={result.overall_verdict} />

          <div style={{
            background: "#1e2130",
            border: "1px solid #2d3148",
            borderRadius: 16,
            padding: "1.25rem",
            marginBottom: "1.25rem"
          }}>
            <p style={{
              fontSize: "0.7rem",
              textTransform: "uppercase",
              letterSpacing: "0.08em",
              color: "#475569",
              marginBottom: 10
            }}>Transcript</p>
            <p style={{
              color: "#94a3b8",
              fontSize: "0.88rem",
              lineHeight: 1.7,
              wordBreak: "break-word"
            }}>{result.transcript}</p>
          </div>

          {result.claims?.length > 0 && (
            <div>
              <p style={{
                fontSize: "0.7rem",
                textTransform: "uppercase",
                letterSpacing: "0.08em",
                color: "#475569",
                marginBottom: 12
              }}>
                Claims Analyzed ({result.claims.length})
              </p>
              {result.claims.map((c, i) => <ClaimCard key={i} claim={c} />)}
            </div>
          )}
        </>
      )}
    </div>
  )
}