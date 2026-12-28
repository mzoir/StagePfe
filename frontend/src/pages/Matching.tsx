
import { useState } from "react";
import {
  Target,
  BrainCircuit,
  CheckCircle2,
  Sparkles,
  ExternalLink,
} from "lucide-react";

import PageHeading from "../components/PageHeading";
import { analyzeMatching, MatchingResult } from "../lib/api";

export default function Matching() {
  const [role, setRole] = useState("Stage PFE / Développeur IA");
  const [skills, setSkills] = useState(
    "Python, React, Laravel, SQL, Machine Learning, LLM, RAG"
  );
  const [city, setCity] = useState("Toutes les villes");
  const [jobType, setJobType] = useState("Tous");

  const [results, setResults] = useState<MatchingResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [analyzed, setAnalyzed] = useState(false);

  const handleAnalyze = async () => {
    if (!role.trim() || !skills.trim()) {
      setError("Veuillez renseigner le poste et vos compétences.");
      return;
    }

    try {
      setLoading(true);
      setError("");
      setAnalyzed(false);

     const data = await analyzeMatching({
  role,
  skills,
  location: city,
  job_type: jobType,
});

console.log("Matching API response:", data);

setResults(
  Array.isArray(data.results) ? data.results : []
);

setAnalyzed(true);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Une erreur est survenue pendant l'analyse."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <PageHeading
        eyebrow="INTELLIGENCE ARTIFICIELLE"
        title="AI Matching"
        description="Préparez votre profil pour identifier les opportunités les plus pertinentes."
      />

      <div className="matching-grid">
        <section className="panel profile-panel">
          <div className="panel-heading">
            <div>
              <h2><Target size={18} /> Votre profil candidat</h2>
              <p>
                Ces informations serviront à analyser votre compatibilité
                avec les offres.
              </p>
            </div>
            <span className="draft-badge">Profil candidat</span>
          </div>

          <label className="field-label" htmlFor="target-role">
            Poste recherché
          </label>
          <input
            id="target-role"
            className="form-control"
            value={role}
            onChange={(e) => setRole(e.target.value)}
            placeholder="Ex : Stage PFE Développeur IA"
          />

          <label className="field-label" htmlFor="candidate-skills">
            Compétences et technologies
          </label>
          <textarea
            id="candidate-skills"
            className="form-control textarea"
            value={skills}
            onChange={(e) => setSkills(e.target.value)}
            rows={4}
            placeholder="Python, React, Laravel, SQL..."
          />

          <label className="field-label" htmlFor="candidate-city">
            Localisation souhaitée
          </label>
          <select
            id="candidate-city"
            className="form-control"
            value={city}
            onChange={(e) => setCity(e.target.value)}
          >
            <option>Toutes les villes</option>
            <option>Casablanca</option>
            <option>Rabat</option>
            <option>Marrakech</option>
            <option>Tanger</option>
            <option>Fès</option>
          </select>

          <label className="field-label" htmlFor="candidate-type">
            Type d'opportunité
          </label>
          <select
            id="candidate-type"
            className="form-control"
            value={jobType}
            onChange={(e) => setJobType(e.target.value)}
          >
            <option value="Tous">Tous</option>
            <option value="Stage PFE">Stage PFE</option>
            <option value="Stage">Stage</option>
            <option value="CDI">CDI</option>
            <option value="CDD">CDD</option>
          </select>

          <button
            className="btn btn-primary"
            onClick={handleAnalyze}
            disabled={loading}
          >
            {loading ? (
              <>
                <Sparkles size={16} />
                Analyse IA en cours...
              </>
            ) : (
              <>
                <BrainCircuit size={16} />
                Lancer le matching IA
              </>
            )}
          </button>

          {error && <p className="form-hint">{error}</p>}

          <p className="form-hint">
            L'analyse est réalisée à partir des offres enregistrées
            dans la base de données.
          </p>
        </section>

        <section className="panel matching-preview">
          <div className="ai-orb">
            <BrainCircuit size={30} />
          </div>

          <span className="coming-label">
            {loading ? "ANALYSE EN COURS" : "GROQ AI MATCHING"}
          </span>

          <h2>
            {loading
              ? "Analyse de votre profil..."
              : "Un matching qui comprend votre profil."}
          </h2>

          <p>
            Le moteur IA compare vos compétences et vos objectifs
            avec le contenu des annonces pour identifier les meilleures
            opportunités.
          </p>

          <div className="match-steps">
            <div>
              <span>01</span>
              <strong>Profil candidat</strong>
              <small>Compétences & objectifs</small>
            </div>
            <div>
              <span>02</span>
              <strong>Analyse des offres</strong>
              <small>Analyse avec Groq</small>
            </div>
            <div>
              <span>03</span>
              <strong>Score de matching</strong>
              <small>Recommandations classées</small>
            </div>
          </div>

          <div className="privacy-note">
            <CheckCircle2 size={15} />
            Les scores sont calculés à partir des résultats de l'analyse IA.
          </div>
        </section>
      </div>

      {analyzed && (
        <section className="panel matching-results">
          <div className="panel-heading">
            <div>
              <h2><Sparkles size={18} /> Résultats du matching IA</h2>
              <p>{results.length} opportunité(s) analysée(s)</p>
            </div>
          </div>

          {results.length === 0 ? (
            <p>Aucune offre correspondante n'a été trouvée.</p>
          ) : (
        
results.map((result, index) => (
  <article
    className="matching-result-card"
    key={result.job?.id ?? index}
  >
    <div className="matching-result-header">
      <div>
        <h3>{result.job?.title}</h3>
        <p>
          {result.job?.company} — {result.job?.location}
        </p>
      </div>

      <strong className="matching-score">
        {result.score}%
      </strong>
    </div>

    <p>{result.reason}</p>

    <div>
      <strong>Compétences correspondantes</strong>
      <div className="matching-skills">
        {result.matching_skills?.map((skill) => (
          <span key={skill}>{skill}</span>
        ))}
      </div>
    </div>

    <div>
      <strong>Compétences à développer</strong>
      <div className="matching-skills missing">
        {result.missing_skills?.map((skill) => (
          <span key={skill}>{skill}</span>
        ))}
      </div>
    </div>

    <p>{result.recommendation}</p>

    {result.job?.url && (
      <a
        href={result.job.url}
        target="_blank"
        rel="noreferrer"
      >
        Consulter l'offre <ExternalLink size={14} />
      </a>
    )}
  </article>
))

          )}
        </section>
      )}
    </>
  );
}
