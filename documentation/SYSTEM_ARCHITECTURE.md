# SYSTEM ARCHITECTURE
# CivicEye – Technical Architecture and System Design

## 1. Architecture Overview
CivicEye uses a modular, layered Flask web application architecture. It separates presentation, application routes, business logic, data access, database storage, file storage and future AI/analytics services.

## 2. High-Level Architecture
```text
Citizen / Administrator
          |
          v
      Web Browser
          |
       HTTPS
          |
          v
     Flask Application
          |
 Authentication and Authorisation
          |
      Flask Blueprints
          |
     Business Services
          |
      SQLAlchemy ORM
          |
    SQLite / PostgreSQL

Supporting services:
- Secure image storage
- Leaflet map integration
- Dashboard analytics
- Future AI services
```

## 3. System Actors
### Citizen
Registers, logs in, submits complaints, uploads photographs, provides location information and tracks reports.

### Administrator
Reviews complaints, updates status, adds remarks and views permitted analytics.

### Future AI Services
May suggest categories, potential duplicates, severity, hotspots and trends. AI must remain advisory.

## 4. Application Layers
### Presentation Layer
HTML templates, CSS, JavaScript, Bootstrap components, forms, dashboards and tracking pages.

### Application Layer
Flask routes, Blueprints, authentication, authorisation, request validation and session management.

### Business Logic Layer
Complaint creation, reference generation, status transitions, upload processing, dashboard calculations, search and filters.

### Data Access Layer
SQLAlchemy models, relationships, queries and transaction handling.

### Database Layer
Users, complaints and complaint updates.

### File Storage Layer
Complaint photographs stored outside public static paths and delivered through authorised routes.

### AI Layer
An isolated future module. Core complaint submission and tracking must work if AI is unavailable.

## 5. Recommended Project Structure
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

## 6. Database Architecture
### User
- id (primary key)
- full_name
- email (unique)
- password_hash
- role
- created_at
- is_active

### Complaint
- id (primary key)
- reference_number (unique)
- user_id (foreign key)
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
- id (primary key)
- complaint_id (foreign key)
- updated_by (foreign key)
- previous_status
- new_status
- remarks
- created_at

## 7. Database Relationships
- One User can submit many Complaints; each Complaint belongs to one User.
- One Complaint can have many ComplaintUpdate records; each update belongs to one Complaint.
- One Administrator can create many update records.

Use appropriate foreign keys, constraints and indexes.

## 8. Complaint Submission Flow
1. Citizen logs in and opens the report form.
2. Citizen enters details, image and location.
3. Flask validates the request server-side.
4. Upload service validates and safely stores the image.
5. Complaint service generates a unique reference.
6. Complaint and initial history record are saved in a database transaction.
7. User receives confirmation and the reference.
8. If the database operation fails, clean up any newly stored file where appropriate.

## 9. Complaint Tracking Flow
1. Citizen logs in.
2. Application retrieves only complaints owned by that user.
3. Citizen selects a complaint.
4. Server verifies ownership.
5. Application retrieves complaint and chronological history.
6. Details and timeline are rendered.

## 10. Administrator Status Update Flow
1. Administrator logs in.
2. Server verifies administrator permission.
3. Administrator opens a complaint and selects a new status.
4. Application validates the permitted transition and remarks.
5. Complaint status and history record are updated in one transaction.
6. Administrator receives confirmation.

Rejection requires a reason. Never overwrite previous history.

## 11. Authentication and Authorisation
Use Flask-Login for session management. Implement explicit server-side checks for authenticated users, citizens and administrators. A citizen must not gain admin privileges by editing frontend data. Verify complaint ownership on every citizen-facing detail/download action. Hiding buttons is not authorisation.

## 12. Upload Architecture
The upload service must check file presence, size, actual image content, allowed format and readability; generate a random filename; process safely; store outside static paths; associate the stored name with the complaint; and serve only after appropriate access checks.

## 13. Map Architecture
Leaflet displays validated coordinates from the database. Ignore missing or invalid coordinates. Markers show only permitted information. Manual address entry remains available. Follow tile-provider attribution and usage terms.

## 14. Analytics Architecture
Dashboard services calculate totals, status/category counts and date trends. Chart.js renders aggregated results. Analytics must reflect database records.

## 15. Future AI Architecture
```text
Complaint Data
      |
Data Validation
      |
AI Processing
      |
Suggested Result
      |
Human Review
      |
Approved Application Action
```
Potential modules: text classification, image classification, duplicate suggestions, severity assistance, hotspot analysis and forecasting. Store model/version/evaluation information where relevant. AI must not independently reject complaints.

## 16. Deployment Architecture
Development: Windows, VS Code, Python virtual environment, Flask development server and SQLite.

Production may use a Python-compatible host, production WSGI server, PostgreSQL, environment-based configuration, HTTPS, secure cookies, persistent storage and backups. Never use Flask's development server in production.

## 17. Security Architecture
Implement password hashing, CSRF protection, authentication, role-based authorisation, secure upload handling, input validation, safe database operations, session protection, error handling and restricted complaint access. Refer to `SECURITY.md` for detailed controls.

## 18. Scalability
Possible later improvements include PostgreSQL, PostGIS, background processing, notifications, advanced analytics, AI inference services and authorised API integrations. Add components only when justified by real requirements.

## 19. Architecture Objective
The architecture must be modular, secure, testable and suitable for incremental development over three academic semesters.
