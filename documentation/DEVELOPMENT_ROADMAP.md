# DEVELOPMENT ROADMAP
# CivicEye – Three-Semester Development Plan

## 1. Project Vision
Develop CivicEye over three academic semesters. Semester 1 establishes a working civic reporting and tracking platform. Semester 2 adds AI-assisted intelligence. Semester 3 focuses on advanced analytics, geographical intelligence and smart-city decision support. The application must remain functional at every stage.

## 2. Semester 1 – Working MVP
### Objective
Deliver a complete and functional civic issue reporting and tracking application.

### Stage 1: Development Environment
- Verify Python and configure VS Code.
- Create project folder and virtual environment.
- Install Flask dependencies.
- Configure Git and initial folders.
**Outcome:** Flask application runs locally.

### Stage 2: Application Foundation
- Create application factory and configuration.
- Configure Flask extensions and SQLite.
- Create home page and health-check endpoint.
- Verify database connection.
**Outcome:** Modular application foundation.

### Stage 3: Database Design
- Create User, Complaint and ComplaintUpdate models.
- Configure relationships and constraints.
- Create tables and test operations.
**Outcome:** Working database structure.

### Stage 4: Authentication
- Registration, login and logout.
- Password hashing and session management.
- Role-based access.
- Controlled administrator setup.
**Outcome:** Secure citizen/admin authentication.

### Stage 5: Complaint Submission
- Complaint form and category selection.
- Description, image upload and validation.
- Address and optional coordinates.
- Unique reference generation and persistence.
**Outcome:** Citizens can submit complaints.

### Stage 6: Citizen Dashboard
- Dashboard counts and complaint list.
- Complaint details and tracking.
- Status history and remarks.
**Outcome:** Citizens can monitor their own complaints.

### Stage 7: Administrator Dashboard
- Dashboard and all-complaint list.
- Search, filters and details.
- Status updates and remarks.
- Rejection reason validation and history.
**Outcome:** Administrators can manage complaints.

### Stage 8: Maps and Analytics
- Integrate Leaflet.
- Display reports with valid coordinates.
- Add database-driven category/status/monthly charts with Chart.js.
**Outcome:** Basic geographic and statistical visualisation.

### Stage 9: Testing
Test registration, login, logout, permissions, complaint submission, upload validation, reference generation, tracking, status updates, statistics and responsiveness. Fix bugs and security issues.
**Outcome:** Stable Semester 1 application.

### Stage 10: Documentation and Demonstration
Prepare project report, database and architecture diagrams, screenshots, test evidence, user manual, demo data and final presentation.
**Outcome:** Demonstrable, documented MVP.

## 3. Semester 2 – CivicEye Intelligence
### Objective
Introduce AI-assisted civic analysis without making AI necessary for core reporting.

### Feature 1: AI Complaint Classification
- Collect suitable labelled data.
- Clean and prepare dataset.
- Train a baseline model.
- Evaluate and document results.
- Integrate category suggestions.
- Allow human correction.
Evaluate accuracy, precision, recall, F1-score and confusion matrix. Do not claim results without measurement.

### Feature 2: Duplicate Complaint Detection
Use text similarity, geographic proximity, submission time and image similarity where practical. Suggest possible duplicates to a human reviewer; never automatically delete or merge complaints.

### Feature 3: Severity Assistance
Provide advisory Low, Medium, High or Critical suggestions using available evidence. Keep human review and override.

### Feature 4: Geographical Hotspot Analysis
Explore grid aggregation, clustering, DBSCAN and density analysis. Display results on a map.

### Feature 5: Advanced Analytics
Add category trends, location-based trends, recurring issue analysis, complaint-volume changes and time comparisons.

### Semester 2 Deliverables
AI classification module, duplicate suggestions, severity assistance, hotspot analysis, improved analytics, model evaluation report and updated documentation.

## 4. Semester 3 – Smart City Decision Support
### Objective
Extend CivicEye into an advanced civic analytics and decision-support platform.

### Feature 1: Trend Forecasting
Use historical data for possible future complaint patterns only when enough reliable data exists. Clearly label predictions as estimates.

### Feature 2: Recurrence Analysis
Identify locations/categories with repeated reports. Show repeat counts, historical trends, locations and application-level status history.

### Feature 3: Resource Allocation Decision Support
Provide analytical insights using reported severity, similar report counts, geographic concentration and age of unresolved reports. Do not automate government decisions.

### Feature 4: Advanced GIS
Consider PostgreSQL/PostGIS for spatial queries, distance calculations, clustering and area aggregation.

### Feature 5: Authorised Data Integration
Explore verified open-data sources and authorised government APIs. Do not scrape restricted services or claim official integration without permission.

### Feature 6: Explainable Insights
Show why a location was identified as a hotspot, which factors influenced advisory priority, what historical trends support a prediction and relevant data limitations.

### Semester 3 Deliverables
Advanced analytics, forecasting if data supports it, recurrence analysis, GIS functionality, decision-support insights, authorised integrations where possible, model monitoring and final documentation.

## 5. Milestone Sequence
| Milestone | Expected Result |
|---|---|
| M1 | Environment configured |
| M2 | Flask application running |
| M3 | Database created |
| M4 | Authentication working |
| M5 | Complaint submission working |
| M6 | Citizen dashboard working |
| M7 | Administrator dashboard working |
| M8 | Complaint tracking working |
| M9 | Maps and analytics working |
| M10 | MVP tested and documented |
| M11 | AI classification |
| M12 | Duplicate detection |
| M13 | Severity assistance |
| M14 | Hotspot analysis |
| M15 | Forecasting and advanced GIS |

## 6. Development Priorities
1. Correctness.
2. Security.
3. Core functionality.
4. Usability.
5. Testing.
6. Maintainability.
7. AI enhancements.
8. Advanced analytics.

Do not spend excessive time on animations while core features are incomplete.

## 7. Testing Strategy
### Authentication
Valid/duplicate registration, invalid/valid login, logout and restricted routes.

### Complaint
Valid submission, missing fields, invalid category, invalid/oversized image, missing location and unique reference generation.

### Authorisation
Citizen accesses own complaint, attempts another citizen's complaint, attempts admin pages and administrator accesses management.

### Status
Valid/invalid transitions, missing rejection reason, history creation and timeline display.

### Analytics
Correct totals, category/status counts and date aggregation.

## 8. Version Control
Use Git throughout development. Suggested commits: initial setup, Flask foundation, database, authentication, complaint submission, citizen dashboard, admin dashboard, tracking, maps/analytics and testing/security improvements. Never commit secrets or private complaint information.

## 9. Risk Management
- **Poor AI performance:** Keep AI advisory and evaluate against suitable data.
- **Insufficient data:** Use baseline methods and document limitations.
- **Excessive complexity:** Complete MVP first.
- **Hosting costs:** Start locally and verify current hosting limits.
- **Sensitive data exposure:** Enforce access controls, secure uploads and data minimisation.
- **External service outage:** Keep core application functional without maps or AI APIs.

## 10. Final Project Vision
By the end of three semesters, CivicEye should evolve from a civic reporting and tracking platform into an intelligent civic analytics and decision-support system. Every claimed feature must be implemented, tested and documented.
