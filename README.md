# Verion

**From registration to recognition.** A unified platform for event registration, verified participation, attendance approvals and post-event management for college events.

> **Status: early development.** The problem research is done and the first version is being built. Items marked *(planned)* are not built yet. This README is updated as features ship.

<!-- CI badge goes here once GitHub Actions is set up -->
<!-- Live demo link goes here once deployed -->

---

## The problem

At most college events, registration lives in Google Forms, attendance is taken by hand, and the final list reaches teachers days later. Participants who attended are sometimes missing from the final list, and certificates or attendance credit arrive late or never.

### What I found (survey of 9 students)

I surveyed 9 students (5 organisers, 4 participants) about the last event they were part of. Mostly technical events, with sizes from about 40 to 300 people. It is a small sample, so I treat it as early evidence, not proof.

- **Registration:** 9 of 9 used Google Forms. Seat limits were mostly handled by closing registration when full.
- **Trust gap:** 3 of 4 participants said they were present at an event but missing from the final attendance list "a few times". One never received proof of attendance.
- **Hardest stages** (7 people answered, up to 3 each): approvals and signatures (5), attendance verification (4), seat limits and cancellations (3), communication (3), certificates (3), check-in (2).
- **How attendance is taken today:** mic call-outs, printed sheets, signature sheets, a manual spreadsheet. Only 2 events used QR codes.
- **Approvals vary:** only 2 of 9 events needed any approval. One had a three-step chain (event manager, HOD, subject teachers) that took over a week. So approval is built as an optional per-event setting, not a requirement.
- **Concerns about using a tool:** data privacy and security came up most, followed by check-in that works with poor internet, access control and hidden costs.

## What Verion does

The goal is one place where an organiser can run an event from registration to a verified attendance record, and a participant can prove they attended.

### Version 1 *(in progress)*
- Accounts with roles: organiser and participant
- Create an event with a seat limit
- Register for an event (no overbooking)
- Personal QR code per registration, signed and time-limited
- Organiser check-in by scanning QR codes
- Attendance list with export to CSV

### Later *(planned)*
- Certificates generated from verified attendance
- Check-in that tolerates poor internet connectivity
- Waitlist and cancellations
- Optional per-event approval chain (teacher, coordinator, HOD)
- Attendance analytics

## Design decisions

- **QR codes can't be forged or reused across events.** Codes are signed and expire, and each check-in is validated on the server.
- **No overbooking.** Seat counts are enforced inside database transactions, with tests for simultaneous registrations.
- **Privacy by design.** Collect the minimum data, restrict access by role, and let organisers see only their own events.
- **Approval is optional.** The survey showed it is not universal, so it is a setting, not a mandatory flow.

## Tech stack 

| Area | Choice |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL, SQLAlchemy, Alembic migrations |
| Auth | JWT with role-based access |
| Tests | pytest |
| Local setup | Docker, Docker Compose |
| CI | GitHub Actions |
| Cloud | AWS |
| Frontend | Simple web UI |

## Database Design

Verion uses PostgreSQL with SQLAlchemy models and Alembic migrations.


![Verion Database Schema](docs/db_verion_.png)

### Database Tables

| Table | Purpose |
|---|---|
| `users` | Stores organiser and participant accounts |
| `events` | Stores event details, organiser reference, seat limit and schedule |
| `registrations` | Connects participants to events and tracks registration status |
| `check_ins` | Stores verified attendance records and verification details |

**Key relationships:**
- One organiser can create multiple events.
- Participants can register for multiple events.
- Each event can have multiple registrations.
- Each registration can have at most one check-in.

### Migrations

Alembic manages database schema changes. The initial migration creates all four tables with their foreign keys, constraints and indexes.

## API Endpoints

| Method | Endpoint | Description | Status |
|---|---|---|---|
| GET | `/health` | Application health check | Implemented |
| GET | `/health/db` | Database connectivity check | Implemented |
| POST | `/auth/register` | User registration with secure password hashing | Implemented |
| POST | `/auth/login` | Authenticate user and issue JWT | Implemented |
| GET  | `/auth/me` | Retrieve authenticated user profile| Implemented |
| GET  | `/auth/organizer-only`	| Organisers only (temporary testing endpoint) | Implemented |

### Authentication and Security

- Secure password hashing using Argon2id.
- JWT-based authentication with token expiration and signature verification.
- HTTPBearer authentication for protected endpoints.
- Role-Based Access Control (RBAC) for students and organisers.
- Reusable authentication and authorization dependencies.
- Server-side role verification using PostgreSQL.
- Public registration restricted to the student role to prevent privilege escalation.

## Testing

Verion uses pytest and FastAPI's TestClient for automated integration testing.

### Testing infrastructure

- Separate PostgreSQL test database (`verion_test_db`).
- FastAPI dependency overrides for database isolation.
- Reusable pytest fixtures for database sessions, registered users and authentication headers.
- Automatic test setup and cleanup.
- Isolated test data for each test case.

### Current test coverage

| Test case | Status |
|---|---|
| Successful user registration | Passed |
| Successful login | Passed |
| Incorrect password rejection | Passed |
| Invalid JWT rejection | Passed |
| Authenticated user profile retrieval | Passed |
| Unauthenticated organiser endpoint access | Passed |
| Student access restriction | Passed |
| Authorised organiser access | Passed |

**Current status: 8/8 integration tests passing.**

### Running tests locally

Ensure the PostgreSQL Docker container is running and `TEST_DATABASE_URL` points to the dedicated test database.

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run the test suite:

```bash
python -m pytest -v
```

## Getting started

### Prerequisites

- Python 3.11+
- Docker Desktop
- Docker Compose

### Setup

1. Clone the repository.
2. Create a `.env` file using `.env.example`.
3. Start the application:

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`.

API documentation: `http://localhost:8000/docs`

## Roadmap

- [x] Problem research and survey
- [x] Data model and project structure
- [ ] Authentication and roles
- [ ] Events and registration with seat limits
- [ ] Signed QR codes and check-in
- [ ] Attendance list and CSV export
- [ ] Automated tests and CI
- [ ] Simple web interface
- [ ] First deployment on AWS
- [ ] Pilot at a real college event

## Author

Built by [Sonakshi Gupta](https://github.com/sonakshigupta29).
