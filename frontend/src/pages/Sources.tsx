import { Building2, CheckCircle2, Clock3, Database, Globe2, MoreHorizontal, RefreshCw } from "lucide-react";
import { PageHeading } from "../components/common";

export type SourceRow = { name: string; total: number; last_seen: string | null };
type Props = { sources: SourceRow[]; apiOnline: boolean };

const demoSources: SourceRow[] = [
  { name: "Google News RSS", total: 172, last_seen: "2026-11-29" },
  { name: "Rekrute", total: 38, last_seen: "2026-11-28" },
  { name: "Stagiaires.ma", total: 24, last_seen: "2026-11-27" },
  { name: "Pages carrières", total: 14, last_seen: "2026-11-26" },
];

function displayDate(value: string | null) {
  if (!value) return "Non disponible";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "Non disponible" : new Intl.DateTimeFormat("fr-FR", { day: "2-digit", month: "short" }).format(date);
}

export default function Sources({ sources, apiOnline }: Props) {
  const rows = apiOnline ? sources : demoSources;

  return (
    <>
      <PageHeading
        eyebrow="COLLECTE AUTOMATISÉE"
        title="Sources de collecte"
        description="Suivez les sources qui alimentent votre base d’opportunités."
        action={<button className="btn btn-primary" onClick={() => alert("Le déclenchement manuel sera disponible après intégration du scheduler.")}><RefreshCw size={15} /> Lancer une collecte</button>}
      />
      <div className="source-summary">
        <div className="panel source-summary-card"><div className="stat-icon blue"><Database size={18} /></div><div><span>Sources configurées</span><strong>{rows.length}</strong></div></div>
        <div className="panel source-summary-card"><div className="stat-icon green"><CheckCircle2 size={18} /></div><div><span>Annonces collectées</span><strong>{rows.reduce((sum, row) => sum + row.total, 0)}</strong></div></div>
        <div className="panel source-summary-card"><div className="stat-icon amber"><Clock3 size={18} /></div><div><span>Dernière activité</span><strong>À vérifier</strong></div></div>
      </div>
      <section className="panel source-list-panel">
        <div className="panel-heading"><div><h2>Vos sources</h2><p>Sources configurées dans le projet Python</p></div><span className="count-bubble">{rows.length} sources</span></div>
        {rows.length ? rows.map((source, index) => (
          <div className="source-row" key={source.name}>
            <div className="source-logo">{index === 0 ? <Globe2 size={20} /> : <Building2 size={20} />}</div>
            <div className="source-info"><strong>{source.name}</strong><span>Collecteur configuré · annonces associées : {source.total}</span></div>
            <div className="source-last"><span className="status-muted-dot" /> {displayDate(source.last_seen)}</div>
            <span className="source-enabled">Configurée</span>
            <button className="row-action" title="Détails"><MoreHorizontal size={18} /></button>
          </div>
        )) : <div className="empty-state">Aucune source trouvée dans la base.</div>}
      </section>
      <p className="section-footnote">Les statuts d’exécution seront affichés lorsque le suivi des tâches de collecte sera ajouté au backend.</p>
    </>
  );
}
