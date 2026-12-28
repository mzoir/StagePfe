
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000/api/v1",
  headers: {
    "Content-Type": "application/json",
  },
});

// ===============================
// JOBS
// ===============================

export interface Job {
  id: number;
  title: string;
  company: string;
  location: string;
  job_type: string;
  domain: string;
  description: string;
  url: string;
  source: string;
  published_at: string;
  first_seen_at: string;
}

export interface DashboardStats {
  total_jobs: number;
  pfe_jobs: number;
  internship_jobs: number;
  sources_count: number;
  recent_jobs: Job[];
  jobs_by_day: { day: string; total: number }[];
  jobs_by_domain: { name: string; total: number }[];
}

export async function getDashboard(): Promise<DashboardStats> {
  const response = await api.get("/dashboard");
  return response.data;
}

export async function getJobs(params: Record<string, unknown> = {}) {
  const response = await api.get("/jobs", { params });
  return response.data;
}

export async function getSources() {
  const response = await api.get("/sources");
  return response.data;
}

// ===============================
// AUTOMATIC COLLECTION
// ===============================

export interface SyncResult {
  source: string;
  collected: number;
  inserted: number;
  duplicates: number;
}

export async function syncStagiaires(): Promise<SyncResult> {
  const response = await api.post("/jobs/sync/stagiaires");
  return response.data;
}
export async function syncIndeed(): Promise<SyncResult> {
  const response = await api.post("/jobs/sync/indeed");
  return response.data;
}

// ===============================
// AI MATCHING
// ===============================

export type MatchingRequest = {
  role: string;
  skills: string;
  location: string;
  job_type: string;
};

export type MatchingResult = {
  job: Job;
  score: number;
  decision: string;
  matching_skills: string[];
  missing_skills: string[];
  reason: string;
  recommendation: string;
};

export type MatchingResponse = {
  profile: string;
  analyzed_count: number;
  results: MatchingResult[];
};


export async function analyzeMatching(
  data: MatchingRequest
): Promise<MatchingResponse> {
  const response = await api.post("/matching/analyze", data);
  return response.data;
}

export default api;
