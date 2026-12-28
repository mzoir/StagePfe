
import { useMemo, useState } from "react";
import {
  CalendarDays,
  Filter,
  MapPin,
  RefreshCw,
  Search,
  SlidersHorizontal,
  Sparkles,
} from "lucide-react";

import type { Job } from "../lib/api";
import { PageHeading, JobTable } from "../components/common";

type Props = {
  jobs: Job[];
  loading: boolean;
  apiOnline: boolean;
  onRefresh?: () => Promise<void> | void;
};

export default function Jobs({
  jobs,
  loading,
  apiOnline,
  onRefresh,
}: Props) {
  const [query, setQuery] = useState("");
  const [type, setType] = useState("Tous");
  const [city, setCity] = useState("Toutes");
  const [domain, setDomain] = useState("Tous");

  const filtered = useMemo(() => {
    return jobs
      .filter((job) =>
        `${job.title} ${job.company ?? ""} ${job.domain ?? ""} ${job.location ?? ""}`
          .toLowerCase()
          .includes(query.toLowerCase())
      )
      .filter(
        (job) =>
          type === "Tous" ||
          (job.job_type ?? "").toLowerCase().includes(type.toLowerCase())
      )
      .filter((job) => city === "Toutes" || job.location === city)
      .filter((job) => domain === "Tous" || job.domain === domain)
      .sort((a, b) => {
        const dateA = new Date(
          a.published_at || a.first_seen_at
        ).getTime();

        const dateB = new Date(
          b.published_at || b.first_seen_at
        ).getTime();

        return dateB - dateA;
      });
  }, [jobs, query, type, city, domain]);

  const cities = [
    ...new Set(jobs.map((job) => job.location).filter(Boolean)),
  ] as string[];

  const domains = [
    ...new Set(jobs.map((job) => job.domain).filter(Boolean)),
  ] as string[];

  function resetFilters() {
    setQuery("");
    setType("Tous");
    setCity("Toutes");
    setDomain("Tous");
  }

  return (
    <>
      <PageHeading
        eyebrow="OPPORTUNITÉS"
        title="Explorer les offres"
        description="Retrouvez les stages et projets de fin d'études détectés par votre veille."
        action={
          <button
            className="btn btn-outline"
            onClick={resetFilters}
          >
            <RefreshCw size={15} />
            Réinitialiser
          </button>
        }
      />

      <div className="offers-toolbar">
        <div className="search-box">
          <Search size={17} />
          <input
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Rechercher un poste, une entreprise, une compétence..."
          />
        </div>

        <div className="filter-select">
          <Filter size={15} />
          <select value={type} onChange={(e) => setType(e.target.value)}>
            <option>Tous</option>
            <option>PFE</option>
            <option>Stage</option>
          </select>
        </div>

        <div className="filter-select">
          <MapPin size={15} />
          <select value={city} onChange={(e) => setCity(e.target.value)}>
            <option>Toutes</option>
            {cities.map((item) => (
              <option key={item}>{item}</option>
            ))}
          </select>
        </div>

        <div className="filter-select">
          <SlidersHorizontal size={15} />
          <select value={domain} onChange={(e) => setDomain(e.target.value)}>
            <option>Tous</option>
            {domains.map((item) => (
              <option key={item}>{item}</option>
            ))}
          </select>
        </div>
      </div>

      <section className="panel offers-panel">
        <div className="panel-heading">
          <div>
            <h2>
              Offres détectées{" "}
              <span className="count-bubble">{filtered.length}</span>
            </h2>
            <p>
              {apiOnline
                ? "Annonces enregistrées dans PostgreSQL"
                : "API indisponible — données de démonstration"}
            </p>
          </div>

          <span className="select-button">
            <CalendarDays size={14} />
            Plus récentes · 2026–2027
          </span>
        </div>

        <JobTable jobs={filtered} />
      </section>

      {loading && (
        <div className="loading-note">
          Chargement des annonces...
        </div>
      )}
    </>
  );
}
