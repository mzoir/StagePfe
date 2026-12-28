
import { useEffect, useState } from "react";
import { Route, Routes } from "react-router-dom";

import {
  getDashboard,
  getJobs,
  getSources,
  type DashboardStats,
  type Job,
} from "./lib/api";

import Dashboard from "./pages/Dashboard";
import Jobs from "./pages/Jobs";
import Matching from "./pages/Matching";
import Sources from "./pages/Sources";
import Analytics from "./pages/Analytics";
import Settings from "./pages/Settings";

import MainLayout from "./components/MainLayout";

export default function App() {
  const [apiOnline, setApiOnline] = useState(false);
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [jobs, setJobs] = useState<Job[]>([]);
  const [sources, setSources] = useState<
    { name: string; total: number; last_seen: string | null }[]
  >([]);
  const [loading, setLoading] = useState(true);

  async function refresh() {
    setLoading(true);

    try {
      const [dashboard, offers, sourceRows] = await Promise.all([
        getDashboard(),
        getJobs({ page: 1, page_size: 50 }),
        getSources(),
      ]);

      setStats(dashboard);
      setJobs(offers.items);
      setSources(sourceRows);
      setApiOnline(true);
    } catch (error) {
      console.error("Impossible de charger les données de l'API", error);
      setApiOnline(false);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void refresh();
  }, []);

  return (
    <MainLayout>
      {!apiOnline && !loading && (
        <div className="demo-banner">
          API indisponible — vérifiez que le backend FastAPI est démarré.
        </div>
      )}

      <Routes>
        <Route
          path="/"
          element={
            stats ? (
              <Dashboard stats={stats} jobs={jobs} loading={loading} />
            ) : (
              <div className="page-wrap">
                <h2>Dashboard</h2>
                <p>
                  {loading
                    ? "Chargement des données..."
                    : "Impossible de charger les statistiques."}
                </p>
                <button className="btn btn-primary" onClick={refresh}>
                  Réessayer
                </button>
              </div>
            )
          }
        />

        <Route
          path="/offres"
          element={
            <Jobs jobs={jobs} loading={loading} apiOnline={apiOnline} />
          }
        />

        <Route path="/matching" element={<Matching />} />

        <Route
          path="/sources"
          element={
            <Sources sources={sources} apiOnline={apiOnline} />
          }
        />

        <Route
          path="/analytics"
          element={
            stats ? (
              <Analytics stats={stats} />
            ) : (
              <div className="page-wrap">
                <h2>Analytics</h2>
                <p>Données statistiques indisponibles.</p>
              </div>
            )
          }
        />

        <Route path="/settings" element={<Settings />} />

        <Route
          path="*"
          element={
            <div className="page-wrap">
              <h2>404</h2>
              <p>Cette page n'existe pas.</p>
            </div>
          }
        />
      </Routes>
    </MainLayout>
  );
}
