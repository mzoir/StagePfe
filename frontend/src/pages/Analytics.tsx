import { Gauge, BriefcaseBusiness, Target, Zap, Globe2 } from "lucide-react";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import type { DashboardStats } from "../lib/api";
import { PageHeading, StatCard } from "../components/common";

type Props = { stats: DashboardStats };

export default function Analytics({ stats }: Props) {
  return (
    <>
      <PageHeading eyebrow="PERFORMANCE" title="Analytics" description="Comprenez la répartition et l’évolution des opportunités détectées." />
      <div className="stats-grid analytics-stats">
        <StatCard label="Total des annonces" value={stats.total_jobs} note="offres enregistrées" icon={BriefcaseBusiness} tone="blue" trend="Base" />
        <StatCard label="PFE" value={stats.pfe_jobs} note="projets de fin d’études" icon={Target} tone="violet" trend="Type" />
        <StatCard label="Stages" value={stats.internship_jobs} note="stages détectés" icon={Zap} tone="amber" trend="Type" />
        <StatCard label="Sources" value={stats.sources_count} note="origines distinctes" icon={Globe2} tone="green" trend="Web" />
      </div>
      <div className="analytics-grid">
        <section className="panel chart-panel">
          <div className="panel-heading"><div><h2>Offres par domaine</h2><p>Volume par catégorie détectée</p></div></div>
          <div className="large-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={stats.jobs_by_domain} layout="vertical" margin={{ left: 18, right: 15, top: 5, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 5" horizontal={false} stroke="#edf0f5" />
                <XAxis type="number" axisLine={false} tickLine={false} tick={{ fill: "#8b95a7", fontSize: 11 }} />
                <YAxis dataKey="name" type="category" width={125} axisLine={false} tickLine={false} tick={{ fill: "#657086", fontSize: 11 }} />
                <Tooltip />
                <Bar dataKey="total" fill="#5576e8" radius={[0, 6, 6, 0]} barSize={24} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
        <section className="panel analytics-note">
          <div className="insight-icon"><Gauge size={20} /></div>
          <h2>Des indicateurs fiables</h2>
          <p>Les graphiques sont alimentés par les annonces enregistrées dans PostgreSQL. Les métriques de qualité IA seront ajoutées une fois l’enrichissement branché sur la base.</p>
          <div className="analytics-note-row"><span>Score moyen IA</span><strong>Non disponible</strong></div>
          <div className="analytics-note-row"><span>Taux de doublons</span><strong>Non disponible</strong></div>
          <div className="analytics-note-row"><span>Taux de pertinence</span><strong>Non disponible</strong></div>
        </section>
      </div>
    </>
  );
}
