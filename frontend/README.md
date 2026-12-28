# Stage PFE Monitor — Frontend

React + TypeScript + Vite interface for Stage PFE Monitor.

## Prerequisites
- Node.js 20+
- Python environment and PostgreSQL for live data

## Install and run the frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open http://localhost:5173.

If the API is not reachable, the UI switches to clearly labelled demonstration data. It does not represent real collected offers.

## Build

```bash
npm run build
```
