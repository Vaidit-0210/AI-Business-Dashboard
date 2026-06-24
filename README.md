# AI Business Dashboard

An AI-powered business insights and workflow dashboard monorepo.

This project combines a **Next.js + Tailwind CSS frontend** with a **FastAPI backend**, using **Supabase** for data storage and authentication. It includes tools for managing projects, leads, employees, and report generation, plus AI-powered deep-dive insights.

## Features

- Dashboard experience for business metrics and KPIs
- Projects, Leads, Employees, and Reports management
- AI insights endpoint for data-driven recommendations
- Supabase-backed database and authentication
- REST API with OpenAPI docs and metrics endpoints
- Seed data scripts for quick demo setup

## Architecture

- `frontend/` — Next.js application with Tailwind CSS, React Query, Supabase auth, and UI components for dashboard pages.
- `backend/` — FastAPI service exposing CRUD endpoints, AI insight generation, health checks, and Supabase database access.
- `supabase/` — SQL schema and CSV seed files for projects, leads, employees, and reports.
- `docs/` — project documentation and roadmap placeholders.

## Tech Stack

- Frontend: `next`, `react`, `tailwindcss`, `@supabase/supabase-js`, `@tanstack/react-query`
- Backend: `fastapi`, `uvicorn`, `supabase`, `google-genai`, `reportlab`
- Database: Supabase/PostgreSQL
- AI: OpenAI / Google GenAI integration via backend service

## Repository Layout

- `backend/app/main.py` — FastAPI application entrypoint
- `backend/app/routes/` — API route definitions for projects, leads, employees, reports
- `backend/app/services/` — database, auth, AI integration, and config services
- `backend/app/models/` — data models used by the API
- `frontend/src/pages/` — main app pages including dashboard, login, employees, leads, projects, reports
- `supabase/schema.sql` — database schema for tables
- `supabase/seed/` — CSV seed data for initial import

## Getting Started

### Prerequisites

- Node.js 18+ / npm
- Python 3.11+ (or compatible)
- Supabase project or local Supabase instance
- OpenAI API key (optional, required for AI insights)

### 1. Backend Setup

1. Create a Python virtual environment:

   ```powershell
   cd backend
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install backend dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in `backend/` with the following values:

   ```env
   SUPABASE_URL=https://your-supabase-url
   SUPABASE_KEY=your-supabase-service-key
   SUPABASE_SERVICE_ROLE_KEY=your-supabase-service-role-key
   OPENAI_API_KEY=your-openai-api-key
   ```

4. Run the backend:

   ```powershell
   uvicorn app.main:app --reload --port 8000
   ```

5. Visit API docs:

   - `http://localhost:8000/docs`
   - `http://localhost:8000/redoc`

### 2. Frontend Setup

1. Install frontend dependencies:

   ```powershell
   cd frontend
   npm install
   ```

2. Create a `.env.local` file in `frontend/` with your Supabase public values:

   ```env
   NEXT_PUBLIC_SUPABASE_URL=https://your-supabase-url
   NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
   ```

3. Run the frontend:

   ```powershell
   npm run dev
   ```

4. View the app at:

   - `http://localhost:3000`

## Environment Variables

### Backend

- `SUPABASE_URL`
- `SUPABASE_KEY`
- `SUPABASE_SERVICE_ROLE_KEY`
- `OPENAI_API_KEY`

### Frontend

- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY`

## Seed Data

Use `supabase/schema.sql` to create tables in your Supabase database. Then import the CSV files from `supabase/seed/` to populate example data for:

- `projects`
- `leads`
- `employees`
- `reports`

## API Overview

- `GET /` — Root API status
- `GET /health` — Health check
- `GET /api/projects` — Projects list
- `GET /api/leads` — Leads list
- `GET /api/employees` — Employees list
- `GET /api/reports` — Reports list
- `POST /api/insights/deep-dive` — AI-generated business insights
- `GET /api/metrics` — Dashboard metrics summary

## Notes

- The frontend and backend are intentionally separated so each service can run independently.
- Supabase is used for both database storage and authentication.
- AI insights are generated through the backend service and require a configured OpenAI API key.

## Contributing

If you want to extend the project, add new routes, improve the dashboard UI, or wire in more AI-powered reporting, start by reviewing the folder structure and adding tests for new behavior.

---

Built to provide a lightweight, full-stack AI business dashboard with data-driven project, sales, and employee analytics.