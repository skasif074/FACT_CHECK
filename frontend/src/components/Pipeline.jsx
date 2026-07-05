import { Download, Mic, Search, Globe, BarChart2, Check, Loader } from "lucide-react"

const STEPS = [
  { id: 1, icon: Download, label: "Downloading audio" },
  { id: 2, icon: Mic,      label: "Transcribing with Whisper" },
  { id: 3, icon: Search,   label: "Extracting claims" },
  { id: 4, icon: Globe,    label: "Verifying on web" },
  { id: 5, icon: BarChart2, label: "Scoring confidence" },
]

export default function Pipeline({ currentStep }) {
  return (
    <div style={{
      background: "#1e2130",
      border: "1px solid #2d3148",
      borderRadius: 16,
      padding: "1.25rem 1.5rem",
      marginBottom: "1.5rem",
      display: "flex",
      flexDirection: "column",
      gap: 14
    }}>
      {STEPS.map(({ id, icon: Icon, label }) => {
        const done = id < currentStep
        const active = id === currentStep
        return (
          <div key={id} style={{
            display: "flex",
            alignItems: "center",
            gap: 12,
            color: done ? "#6ee7b7" : active ? "#e2e8f0" : "#334155",
            fontSize: "0.9rem",
            transition: "color 0.3s"
          }}>
            <Icon size={16} />
            <span style={{ flex: 1 }}>{label}</span>
            {done && <Check size={14} color="#6ee7b7" />}
            {active && (
              <Loader size={14} style={{ animation: "spin 1s linear infinite" }} />
            )}
          </div>
        )
      })}
      <style>{`@keyframes spin { from { transform: rotate(0deg) } to { transform: rotate(360deg) } }`}</style>
    </div>
  )
}