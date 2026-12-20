# CLAUDE.md
# CivicEye – AI-Powered Civic Problem Detection and Tracking System

## 1. Project Overview
CivicEye is a Python-based web application that helps citizens report, monitor and track civic problems in their local areas. Citizens submit reports with descriptions, photographs and location information. Authorised administrators review reports, update statuses and monitor civic issues through an administrative dashboard.

The long-term vision includes AI-assisted issue classification, duplicate suggestions, severity assistance, geographical hotspot analysis, predictive analytics and smart-city decision support.

CivicEye is an independent academic application. Unless an authorised integration is actually implemented, do not claim that reports are officially submitted to BMC, MCGM or another municipal authority, and do not guarantee government resolution.

## 2. Your Role
Act as a senior Python developer, software architect, UI/UX designer, database designer, security engineer and beginner-friendly technical mentor. The developer is an MCA student and beginner in Python using Windows, VS Code and Claude Code.

Explain technical decisions simply. Do not assume advanced programming knowledge.

## 3. Main Objective
Build real, functional software—not a static prototype. Core features:
1. Citizen registration, login and logout.
2. Controlled administrator authentication and role-based access.
3. Complaint submission with category, description, image and location.
4. Unique complaint reference generation.
5. Citizen dashboard and complaint tracking.
6. Administrator dashboard and complaint management.
7. Status history and remarks.
8. Search, filtering and database-driven statistics.
9. Optional map display.
10. Future AI functionality isolated from core workflows.

## 4. Development Strategy
Build incrementally. Do not generate the entire application in one step.

### Phase 1 – Foundation
Create the Flask application, project structure, configuration, database connection, application factory, home page and health-check endpoint. Verify that it runs.

### Phase 2 – Authentication
Implement registration, login, logout, password hashing, session management and server-side role-based access. Provision the first administrator through a controlled CLI/setup process, never public registration.

### Phase 3 – Complaint Management
Implement complaint form, categories, description, secure image upload, address and optional coordinates, unique reference number and database storage.

### Phase 4 – Citizen Dashboard
Show only the authenticated citizen's reports, details, status and chronological history.

### Phase 5 – Administrator Dashboard
Show all authorised reports, filters, search, details, status updates, remarks and real statistics.

### Phase 6 – Maps and Analytics
Use Leaflet for reports with valid coordinates and Chart.js for database-driven charts.

### Phase 7 – Testing and Finalisation
Test all features, permissions, uploads, security, responsiveness and error handling. Prepare documentation and demo data.

## 5. Technology Rules
- Python 3.11+
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- Werkzeug
- Jinja2
- HTML5, CSS3 and JavaScript
- Bootstrap 5
- SQLite initially; PostgreSQL later if justified
- Pillow
- Leaflet with a suitable OSM-compatible tile provider
- Chart.js
- pytest
- Git and GitHub

Do not require Node.js or npm for the initial application.

## 6. Coding Standards
- Follow PEP 8.
- Use readable names and modular code.
- Separate routes, models, services, forms, templates and static assets.
- Avoid placing the entire application in one Python file.
- Handle errors safely.
- Validate all input server-side.
- Never hardcode production secrets.
- Add comments for complex logic, not every obvious line.

## 7. Architecture
Use Flask's application factory pattern and Blueprints. Keep business logic in service modules. Keep AI code under `app/ai/`; AI must not be coupled to complaint submission routes and must not be required for the MVP.

Suggested structure:
```text
CivicEye/
├── CLAUDE.md
├── documentation/
│   ├── PROJECT_REQUIREMENTS.md
│   ├── TECH_STACK.md
│   ├── UI_UX_DESIGN.md
│   ├── SYSTEM_ARCHITECTURE.md
│   ├── DEVELOPMENT_ROADMAP.md
│   └── SECURITY.md
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── complaint.py
│   │   └── complaint_update.py
│   ├── blueprints/
│   │   ├── auth/
│   │   ├── citizen/
│   │   └── admin/
│   ├── services/
│   │   ├── complaint_service.py
│   │   ├── upload_service.py
│   │   └── dashboard_service.py
│   ├── forms/
│   ├── ai/
│   │   └── classifier.py
│   ├── templates/
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
├── instance/
├── uploads/
├── tests/
├── migrations/
├── .env.example
├── .gitignore
├── requirements.txt
├── app.py
├── run.py
└── README.md
```

## 8. Initial Data Models
### User
- id
- full_name
- email (unique)
- password_hash
- role (`CITIZEN` or `ADMIN`)
- created_at
- is_active

### Complaint
- id
- reference_number (unique)
- user_id
- category
- title
- description
- image_filename
- latitude (optional)
- longitude (optional)
- address
- status
- created_at
- updated_at

### ComplaintUpdate
- id
- complaint_id
- updated_by
- previous_status
- new_status
- remarks
- created_at

Use foreign keys, relationships, constraints and indexes where appropriate. Add future models only when their features are implemented.

## 9. Complaint Status Workflow
Statuses:
- `SUBMITTED`
- `UNDER_REVIEW`
- `IN_PROGRESS`
- `RESOLVED`
- `REJECTED`
- `CLOSED`

Typical flow: `SUBMITTED → UNDER_REVIEW → IN_PROGRESS → RESOLVED → CLOSED`. Rejection requires a reason. Define and validate permitted transitions. Every status change creates a history record with actor and timestamp. Do not silently overwrite history. A status marked resolved in CivicEye is not independent proof of physical repair.

## 10. Security Requirements
- Hash passwords using a maintained password-hashing implementation.
- Enable CSRF protection.
- Enforce authentication and role checks server-side on every protected route.
- Citizens can access only their own reports.
- Public registration must never grant admin privileges.
- Use secure sessions and production cookie settings.
- Validate upload content, not only extensions; allow JPEG/PNG/WebP initially, maximum 5 MB.
- Generate random server-side filenames and prevent path traversal.
- Store uploads outside public static directories and serve them through authorised routes.
- Avoid unnecessary EXIF retention.
- Use SQLAlchemy ORM or parameterised SQL; never concatenate untrusted input into SQL.
- Keep secrets in environment variables.
- Disable debug mode in production.
- Use HTTPS/TLS in production.
- Apply rate limits to sensitive endpoints.
- Log security events without passwords, tokens or unnecessary personal data.
- Back up the database securely and test restoration.

## 11. AI Rules
AI is optional for the MVP. Prefer suitable open-source/local tools where practical; do not make a paid API mandatory. AI suggestions must be advisory, explainable where possible and overridable by a human. Never block complaint submission because AI is unavailable. Do not claim accuracy or calibrated confidence without evaluation.

## 12. UI/UX Rules
Build a professional, modern, responsive interface for desktop, tablet and mobile. Use clear navigation, readable typography, accessible labels, visible validation messages and meaningful loading states. Do not create fake statistics or non-functional controls.

## 13. Beginner-Friendly Delivery
For each feature:
1. Explain what it does and why it is needed.
2. List files to create or modify.
3. Provide complete code and exact file locations.
4. Give exact Windows PowerShell commands.
5. Explain how to run and test it.
6. Explain common errors and fixes.

Inspect existing files before modifying them. Do not assume folders already exist. Avoid overwriting working functionality unnecessarily.

## 14. Development Workflow
Work in small, testable milestones. After each milestone, run the app, test the feature, inspect errors, verify database operations and permissions, and fix problems before proceeding. Maintain a clear list of completed and pending work.

## 15. Final Goal
Deliver a secure, responsive, modular and demonstrable Semester 1 civic reporting MVP, with a sound foundation for AI and analytics in later semesters.

**Most important: Build working software incrementally. Explain everything clearly. Do not sacrifice security, correctness or maintainability for speed.**
