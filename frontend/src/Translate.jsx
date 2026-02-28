import { useState } from "react";
import { Link } from "react-router-dom";
import "./Translate.css";

function Translate() {
  const [fromLanguage, setFromLanguage] = useState("English");
  const [toLanguage, setToLanguage] = useState("French");
  const [statement, setStatement] = useState("Langchain is so funny to learn.");
  const [translation, setTranslation] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleTranslate = async () => {
    if (!statement.trim()) {
      setError("Please provide some text to translate.");
      return;
    }

    setLoading(true);
    setError("");
    setTranslation("");

    try {
      const response = await fetch("/api/translate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          from_language: fromLanguage,
          to_language: toLanguage,
          statement,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        setError(data.error || "Translation failed.");
      } else {
        setTranslation(data.translation);
      }
    } catch (err) {
      setError("Could not reach the server. Is the Flask backend running?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <Link to="/" className="back-link">← Home</Link>

      <div className="card">
        <h1>🌐 Translator</h1>
        <p className="subtitle">Groq + LangChain + React</p>

        <label htmlFor="fromLanguage">From Language</label>
        <input
          id="fromLanguage"
          type="text"
          value={fromLanguage}
          onChange={(e) => setFromLanguage(e.target.value)}
        />

        <label htmlFor="toLanguage">To Language</label>
        <input
          id="toLanguage"
          type="text"
          value={toLanguage}
          onChange={(e) => setToLanguage(e.target.value)}
        />

        <label htmlFor="statement">Text to Translate</label>
        <textarea
          id="statement"
          rows={4}
          value={statement}
          onChange={(e) => setStatement(e.target.value)}
        />

        <button onClick={handleTranslate} disabled={loading}>
          {loading ? "Translating…" : "Translate"}
        </button>

        {error && <div className="error">{error}</div>}

        {translation && (
          <div className="result">
            <h2>Translation</h2>
            <p>{translation}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default Translate;
