import { StrictMode, useState, type FormEvent } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

type Finding = {
  category: string;
  start: number;
  end: number;
  masked: string;
  validation: string;
};

function App() {
  const [text, setText] = useState("");
  const [findings, setFindings] = useState<Finding[] | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setFindings(null);
    setLoading(true);
    try {
      const response = await fetch("/api/v1/scans/text", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
      });
      if (!response.ok) throw new Error(`Scan failed (HTTP ${response.status}).`);
      const result: { findings: Finding[] } = await response.json();
      setFindings(result.findings);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Unable to contact the scanner.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main>
      <header>
        <p className="eyebrow">AI-DLP GUARD / DEVELOPMENT</p>
        <h1>Text detection workspace</h1>
        <p>Inspect fictional sample text with local, rule-based detection.</p>
      </header>
      <div className="notice" role="note">
        Development prototype: no login, monitoring, blocking, or incident storage.
        Do not enter real sensitive data.
      </div>
      <section className="panel" aria-labelledby="scan-title">
        <h2 id="scan-title">Scan text</h2>
        <p>Checks email, PAN, IFSC, and payment card patterns. Results may be incomplete or incorrect.</p>
        <form onSubmit={submit}>
          <label htmlFor="scan-text">Text to inspect</label>
          <textarea id="scan-text" value={text} maxLength={100000} required disabled={loading}
            onChange={(event) => { setText(event.target.value); setFindings(null); setError(""); }}
            placeholder="Enter fictional sample text" />
          <div className="actions">
            <button type="submit" disabled={loading}>{loading ? "Scanning..." : "Scan text"}</button>
            <button type="button" className="secondary" disabled={loading}
              onClick={() => { setText(""); setFindings(null); setError(""); }}>Clear</button>
          </div>
        </form>
      </section>
      <section className="panel" aria-labelledby="results-title" aria-live="polite">
        <h2 id="results-title">Scan results</h2>
        {error && <p className="error" role="alert">{error}</p>}
        {!error && findings === null && <p>Run a scan to see results.</p>}
        {findings !== null && (findings.length === 0
          ? <p>No supported patterns found. This does not mean the text is safe.</p>
          : <ul>{findings.map((finding, index) => (
            <li key={`${finding.category}-${finding.start}-${index}`}>
              <strong>{finding.category.replace("_", " ")}</strong>
              <span>{finding.masked} · {finding.validation} check · characters {finding.start}–{finding.end}</span>
            </li>
          ))}</ul>)}
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
