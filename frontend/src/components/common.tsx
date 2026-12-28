import type { ComponentType, ReactNode } from "react";
import { ArrowUpRight, BriefcaseBusiness, MapPin } from "lucide-react";
import type { Job } from "../lib/api";

export function PageHeading({ eyebrow, title, description, action }: { eyebrow?: string; title: string; description: string; action?: ReactNode }) {
  return <div className="page-heading"><div>{eyebrow && <div className="eyebrow">{eyebrow}</div>}<h1>{title}</h1><p>{description}</p></div>{action && <div className="heading-action">{action}</div>}</div>;
}

type StatProps = { label: string; value: string | number; note: string; icon: ComponentType<{ size?: number }>; tone: string; trend: string };
export function StatCard({ label, value, note, icon: Icon, tone, trend }: StatProps) {
  return <div className="stat-card"><div className="stat-top"><span>{label}</span><div className={`stat-icon ${tone}`}><Icon size={18} /></div></div><div className="stat-value">{value}</div><div className="stat-bottom"><span className="trend"><ArrowUpRight size={14} />{trend}</span><span>{note}</span></div></div>;
}

export function JobTable({ jobs, compact = false }: { jobs: Job[]; compact?: boolean }) {
  if (!jobs.length) return <div className="empty-state"><BriefcaseBusiness size={24} /><strong>Aucune offre trouvée</strong><span>Les annonces apparaîtront ici après la collecte.</span></div>;
  return <div className="table-scroll"><table className="jobs-table"><thead><tr><th>OFFRE / ENTREPRISE</th><th>TYPE</th><th>DOMAINE</th><th>LOCALISATION</th><th>SOURCE</th><th /></tr></thead><tbody>{jobs.map((job) => <tr key={job.id}><td><div className="job-cell"><div className="company-avatar">{(job.company || "E").slice(0, 1).toUpperCase()}</div><div className="job-title-wrap"><strong>{job.title}</strong><span>{job.company || "Entreprise non précisée"} · {formatDate(job.published_at)}</span></div></div></td><td><span className={`type-badge ${(job.job_type || "").toLowerCase().includes("pfe") ? "pfe" : "stage"}`}>{job.job_type || "Stage"}</span></td><td><span className="domain-text">{job.domain || "Informatique"}</span></td><td><span className="location-text"><MapPin size={13} />{job.location || "Maroc"}</span></td><td><span className="source-pill">{job.source || "Source web"}</span></td><td><a className="row-action" href={job.url || "#"} target="_blank" rel="noreferrer" title="Ouvrir l’annonce"><ArrowUpRight size={15} /></a></td></tr>)}</tbody></table></div>;
}

export function StatusLine({ label, status, muted = false }: { label: string; status: string; muted?: boolean }) {
  return <div className="status-line"><span><i className={muted ? "status-muted" : "status-green"} />{label}</span><small>{status}</small></div>;
}

function formatDate(value?: string | null) {
  if (!value) return "Date inconnue";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "Date inconnue" : new Intl.DateTimeFormat("fr-FR", { day: "2-digit", month: "short" }).format(date);
}
