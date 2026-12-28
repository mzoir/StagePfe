import { NavLink } from "react-router-dom";
import {
  Activity, ArrowUpRight, BriefcaseBusiness, Target, Zap, Globe2,
  Sparkles, Gauge, BrainCircuit, ChevronDown
} from "lucide-react";
import {
  Bar, BarChart, CartesianGrid, Cell, Pie, PieChart, ResponsiveContainer,
  Tooltip, XAxis, YAxis
} from "recharts";
import type { DashboardStats, Job } from "../lib/api";
import { PageHeading, StatCard, JobTable, StatusLine } from "../components/common";

type Props = { stats: DashboardStats; jobs: Job[]; loading: boolean };

export default function Dashboard({ stats, jobs, loading }: Props) {
  return (
    <div className="dashboard-content">
      <PageHeading
        eyebrow="TABLEAU DE BORD"
        title="Bonjour, bienvenue 👋"
        description="Voici ce qui se passe sur votre veille des stages et PFE aujourd’hui."
        action={<NavLink to="/offres" className="btn btn-primary">Explorer les offres</NavLink>}
      />

      <div className="stats-grid">
        <StatCard label="Offres collectées" value={stats.total_jobs.toLocaleString("fr-FR")} note="dans votre base de données" icon={BriefcaseBusiness} tone="blue" trend="+12,8%" />
        <StatCard label="Offres PFE" value={stats.pfe_jobs.toLocaleString("fr-FR")} note="projets de fin d’études" icon={Target} tone="violet" trend="+8,4%" />
        <StatCard label="Stages" value={stats.internship_jobs.toLocaleString("fr-FR")} note="opportunités détectées" icon={Zap} tone="amber" trend="+5,2%" />
        <StatCard label="Sources actives" value={stats.sources_count.toLocaleString("fr-FR")} note="sources de collecte" icon={Globe2} tone="green" trend="+2" />
      </div>

      <div className="dashboard-grid">
        <section className="panel chart-panel">
          <div className="panel-heading">
            <div><h2>Activité de collecte</h2><p>Nombre d’offres détectées au fil du temps</p></div>
            <span className="select-button">7 derniers jours <ChevronDown size={14} /></span>
          </div>
          <div className="chart-legend"><span><i className="legend-blue" /> Offres collectées</span><span className="chart-period">Cette semaine</span></div>
          <div className="activity-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={stats.jobs_by_day} margin={{ top: 8, right: 8, left: -22, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 5" vertical={false} stroke="#edf0f5" />
                <XAxis dataKey="day" axisLine={false} tickLine={false} tick={{ fill: "#8b95a7", fontSize: 12 }} dy={10} />
                <YAxis axisLine={false} tickLine={false} tick={{ fill: "#8b95a7", fontSize: 11 }} />
                <Tooltip />
                <Bar dataKey="total" name="Offres" fill="#5576e8" radius={[6, 6, 2, 2]} maxBarSize={34} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>

        <section className="panel distribution-panel">
          <div className="panel-heading"><div><h2>Répartition par domaine</h2><p>Catégories les plus représentées</p></div></div>
          <div className="donut-wrap">
            <div className="donut-chart">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie data={stats.jobs_by_domain} dataKey="total" nameKey="name" innerRadius="67%" outerRadius="90%" paddingAngle={3} stroke="none">
                    {stats.jobs_by_domain.map((_, i) => <Cell key={i} fill={["#5576e8", "#8c72df", "#f4b65f", "#4eb99a", "#b9c2d2"][i % 5]} />)}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
              <div className="donut-center"><strong>{stats.total_jobs}</strong><span>offres</span></div>
            </div>
          </div>
          <div className="domain-legend">
            {stats.jobs_by_domain.map((d, i) => (
              <div key={d.name}><span><i style={{ background: ["#5576e8", "#8c72df", "#f4b65f", "#4eb99a", "#b9c2d2"][i % 5] }} />{d.name}</span><strong>{d.total}</strong></div>
            ))}
          </div>
        </section>
      </div>

      <section className="panel recent-panel">
        <div className="panel-heading"><div><h2>Dernières opportunités</h2><p>Les annonces récemment détectées par votre veille</p></div><NavLink to="/offres" className="text-link">Voir toutes les offres <ArrowUpRight size={15} /></NavLink></div>
        <JobTable jobs={jobs.slice(0, 5)} compact />
      </section>

      <div className="bottom-grid">
        <section className="insight-card">
          <div className="insight-icon"><Sparkles size={19} /></div>
          <div><div className="insight-kicker">INSIGHT IA <span>BIENTÔT</span></div><h3>Votre assistant de recherche arrive.</h3><p>Le moteur de matching analysera les offres selon vos compétences et vos objectifs.</p></div>
          <NavLink to="/matching" className="insight-link">Configurer mon profil <ArrowUpRight size={15} /></NavLink>
        </section>
        <section className="mini-status panel">
          <div className="panel-heading"><div><h2>État du système</h2><p>Composants de la plateforme</p></div><Activity size={17} />
          </div>
          <StatusLine label="Collecteur d’offres" status="À vérifier" muted />
          <StatusLine label="Base de données" status="À vérifier" muted />
          <StatusLine label="Analyse IA Groq" status="À configurer" muted />
        </section>
      </div>
      {loading && <div className="loading-note">Chargement des données…</div>}
    </div>
  );
}
