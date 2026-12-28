import { useState } from "react";
import { PageHeading } from "../components/common";

export default function Settings() {
  const [name, setName] = useState("Candidat informatique");
  const [email, setEmail] = useState("");
  const [notify, setNotify] = useState(true);

  return (
    <>
      <PageHeading eyebrow="CONFIGURATION" title="Paramètres" description="Personnalisez votre espace de veille et vos préférences." />
      <div className="settings-layout">
        <section className="panel settings-panel">
          <div className="panel-heading"><div><h2>Profil utilisateur</h2><p>Informations de votre espace candidat</p></div></div>
          <label className="field-label" htmlFor="profile-name">Nom affiché</label>
          <input id="profile-name" className="form-control" value={name} onChange={(e) => setName(e.target.value)} />
          <label className="field-label" htmlFor="profile-email">Adresse e-mail</label>
          <input id="profile-email" className="form-control" type="email" placeholder="vous@exemple.com" value={email} onChange={(e) => setEmail(e.target.value)} />
          <button className="btn btn-primary" onClick={() => alert("Paramètres modifiés localement pour cette session.")}>Enregistrer les modifications</button>
        </section>

        <section className="panel settings-panel">
          <div className="panel-heading"><div><h2>Notifications</h2><p>Choisissez les alertes à recevoir</p></div></div>
          <div className="setting-toggle">
            <div><strong>Nouvelles opportunités</strong><span>Être alerté lorsqu’une annonce est détectée.</span></div>
            <button className={`toggle ${notify ? "on" : ""}`} onClick={() => setNotify(!notify)} aria-label="Activer les notifications"><i /></button>
          </div>
          <div className="setting-toggle"><div><strong>Résumé hebdomadaire</strong><span>Recevoir un bilan des offres de la semaine.</span></div><span className="soon-badge">Bientôt</span></div>
        </section>

        <section className="panel settings-panel">
          <div className="panel-heading"><div><h2>Connexion backend</h2><p>Configuration de l’API locale</p></div></div>
          <div className="api-config"><span>URL de l’API</span><code>{import.meta.env.VITE_API_URL || "http://localhost:8000/api/v1"}</code></div>
          <div className="api-config"><span>Base de données</span><strong>PostgreSQL · via FastAPI</strong></div>
          <div className="api-config"><span>Analyse IA</span><strong>Groq · intégration à finaliser</strong></div>
        </section>
      </div>
    </>
  );
}
