import { Link } from "react-router-dom";
import "./Home.css";

function Home() {
  return (
    <div className="home">
      <div className="hero">
        <h1>🌐 Translator App</h1>
        <p className="tagline">
          AI-powered translation using Groq, LangChain &amp; React
        </p>
      </div>

      <div className="card info-card">
        <h2>What is this?</h2>
        <p>
          A full-stack translation application that leverages{" "}
          <strong>Groq's</strong> lightning-fast LLM inference and{" "}
          <strong>LangChain LCEL</strong> for prompt composition. Type any text,
          pick your source and target languages, and get an instant translation.
        </p>
      </div>

      <div className="card info-card">
        <h2>How it works</h2>
        <ol>
          <li>You enter text and choose the source &amp; target languages.</li>
          <li>
            The React frontend sends a request to the <strong>Flask</strong> API.
          </li>
          <li>
            Flask uses a <strong>LangChain LCEL chain</strong> (prompt template →
            Groq runnable) to generate the translation.
          </li>
          <li>The translated text is returned and displayed instantly.</li>
        </ol>
      </div>

      <div className="card info-card">
        <h2>Tech Stack</h2>
        <div className="tech-grid">
          <div className="tech-item">
            <span className="tech-icon">⚡</span>
            <strong>Groq</strong>
            <small>Ultra-fast LLM inference</small>
          </div>
          <div className="tech-item">
            <span className="tech-icon">🔗</span>
            <strong>LangChain</strong>
            <small>LCEL prompt &amp; runnable chains</small>
          </div>
          <div className="tech-item">
            <span className="tech-icon">🐍</span>
            <strong>Flask</strong>
            <small>Lightweight Python API</small>
          </div>
          <div className="tech-item">
            <span className="tech-icon">⚛️</span>
            <strong>React</strong>
            <small>Modern frontend UI</small>
          </div>
        </div>
      </div>

      <Link to="/translate" className="cta-button">
        Start Translating →
      </Link>
    </div>
  );
}

export default Home;
