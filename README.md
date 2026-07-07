# Law Recruitment Simulation Platform

## High-Level Project Description
This is a web-based job simulation platform designed for law firm recruiters to objectively assess candidates through realistic, high-pressure workplace scenarios (e.g., "A Morning on Signing Day"). 

The application provides a sandboxed environment mimicking real workplace tools like email (Outlook), team messaging (Teams), and document management (iManage). Candidates face a barrage of conflicting tasks and shifting priorities from different colleagues within a strict one-hour time limit. Because the simulation is designed so that it's impossible to complete all the tasks, the core objective is to rigorously test the applicant's judgment, prioritization, and resilience under overwhelming circumstances rather than just total output.

Finally, an AI-powered Scoring Engine evaluates comprehensive, timestamped event logs alongside the final work produced to generate nuanced feedback and a differentiated competency score.

---

## Technology Stack
- **Backend:** Python (FastAPI with async support, served via Uvicorn)
- **Frontend:** React + Vite JS + Tailwind CSS (Pending setup)
- **Database:** SQLite (for local development and robust event logging)

---

## Structure & Technical Setup

The project relies on a highly analytical, objective event-logging architecture. Rather than relying on subjective frontend assumptions or flooding the database with noise (every mouse coordinate), the telemetry engine separates events into three tiers:

1. **`STATE` Events:** Granular telemetry (`app_entered`, `app_exited`, `text_input_activity`, `mouse_activity`). We aggressively debounce continuous actions into 15-second "heartbeats". The Scoring Engine uses the gaps between these heartbeats to mathematically prove "procrastination" or "reading time" without generating millions of rows.
2. **`ACTION` Events:** Concrete semantic checkpoints (`email_sent`, `document_saved`). These include the actual text payloads (the email body, the draft).
3. **`SYSTEM` Events:** Lifecycle checkpoints (`session_started`, `scenario_injected`). Used to baseline reaction times.

The backend is structured as a standard FastAPI application:
- `backend/app/db.py` — SQLite schema init, exactly matching `schema_design.md` (creates `sessions` and `events` tables, establishes composite indexes on `tier`/`component` and `session_id`/`seq` for fast scoring queries).
- `backend/app/schemas.py` — Pydantic models validating incoming events and responses (enforces the `STATE`/`ACTION`/`SYSTEM` tier enums, validates `content` blobs and `payload` JSONs).
- `backend/app/routers/sessions.py` — API endpoints for session lifecycle: `POST /sessions` to start, `GET /sessions/{id}` to fetch, and `POST /sessions/{session_id}/end` to cleanly complete an assessment.
- `backend/app/routers/events.py` — Contains `POST /events` (the core telemetry sink accepting batches of events from the frontend) and `GET /events?session_id=...&tier=...&component=...&target_id=...` (a flexible query interface for the Scoring Engine).
- `backend/app/main.py` — FastAPI application wiring, including CORS configuration wide open for `http://localhost:5173` (the future Vite dev server).

*(Note: The `schema_design.md` file contains the exhaustive breakdown of the database logic).*

---

## Run Current Setup

Currently, the **Backend** is fully initialized. 

To run the FastAPI backend server on your local machine:

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Activate the Python virtual environment:
   ```bash
   source venv/bin/activate
   ```

3. Start the Uvicorn server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

4. The API will be available at `http://localhost:8000`. You can view the auto-generated interactive documentation at `http://localhost:8000/docs`.

*(The `recruitment_sim.db` SQLite database is automatically generated in the `backend/` directory upon the first startup.)*
