# PROJECT REQUIREMENTS
# CivicEye – AI-Powered Civic Problem Detection and Tracking System

## 1. Introduction
CivicEye is a web-based civic issue reporting and tracking platform. Citizens report local civic problems and monitor application-level progress. Authorised administrators review reports, update statuses and analyse reported issues. Future versions may introduce AI classification, duplicate suggestions, geographical analysis and predictive insights.

## 2. Problem Statement
Citizens encounter problems such as potholes, overflowing garbage bins, water leakage, damaged roads, blocked drains and broken streetlights. Reporting and tracking these issues can be difficult when information is scattered across channels. A centralised platform can organise descriptions, photographs, locations and progress records.

## 3. Objectives
1. Provide a digital platform for civic issue reporting.
2. Allow citizens to upload photographs.
3. Record geographical information.
4. Generate unique complaint references.
5. Let citizens monitor complaint progress.
6. Provide administrators with a management dashboard.
7. Maintain complaint status history.
8. Display useful statistics and geographical distributions.
9. Establish a foundation for AI-assisted analysis.
10. Improve organisation and accessibility of civic complaint information.

## 4. User Roles
### 4.1 Citizen
A citizen can register, log in/out, submit a complaint, select a category, enter a description, upload a photograph, provide an address and optional coordinates, receive a unique reference, view their own complaints, track status and read history/remarks. A citizen must only access their own private records.

### 4.2 Administrator
An administrator can log in through an authorised account, access the admin dashboard, view reports, search/filter, inspect photographs and location details, update status, add remarks, reject invalid reports with a reason, view history and access basic analytics. Public users must not be able to register as administrators.

## 5. Civic Complaint Categories
1. Potholes and damaged roads.
2. Garbage accumulation.
3. Overflowing dustbins.
4. Water leakage.
5. Blocked drainage systems.
6. Broken streetlights.
7. Damaged footpaths.
8. Open manholes.
9. Public property damage.
10. Other civic problems.

The list should be configurable.

## 6. Functional Requirements
### FR-01 User Registration
Allow registration with full name, email, password and confirmation. Validate inputs, enforce unique email addresses and securely hash passwords.

### FR-02 User Login
Authenticate registered users and show safe error messages for invalid credentials.

### FR-03 User Logout
Securely invalidate the user's session.

### FR-04 Complaint Submission
Provide title, category, description, photograph, address and optional latitude/longitude. Validate all required information server-side.

### FR-05 Unique Complaint Reference
Generate a unique reference for every successfully submitted complaint, for example `CVE-2026-000001`. Enforce uniqueness in the database and handle concurrent submissions safely.

### FR-06 Complaint Storage
Store complaint data in the database and photographs in secure file storage.

### FR-07 Citizen Dashboard
Display database-derived counts for total, submitted, under-review, in-progress, resolved and rejected complaints, plus the citizen's own complaint list.

### FR-08 Complaint Tracking
Show reference, title, category, description, photograph, location, submission date, current status, chronological status history and administrative remarks.

### FR-09 Administrator Dashboard
Display total, new, under-review, in-progress, resolved and rejected complaint counts.

### FR-10 Complaint Management
Allow authorised administrators to review reports, update status and add remarks.

### FR-11 Status History
Each status change records complaint ID, previous status, new status, administrator ID, remarks and timestamp.

### FR-12 Search
Allow administrators to search by reference, title, category and authorised citizen information.

### FR-13 Filtering
Support category, status, submission date and location filters where implemented.

### FR-14 Analytics
Display complaints by category, status and submission trend. All charts must use real database data.

### FR-15 Map Display
Display reports with valid coordinates on an interactive map. Manual address entry must remain possible if geolocation is unavailable.

## 7. Non-Functional Requirements
### Performance
Common pages should load efficiently; index frequently queried fields; limit image size; paginate long result lists.

### Security
Hash passwords, enable CSRF protection, enforce server-side authentication and authorisation, validate uploads, restrict citizen data access and protect secrets.

### Reliability
Handle invalid inputs and unexpected errors without exposing sensitive information. Use safe database transactions.

### Usability
Use understandable forms, clear statuses and consistent navigation.

### Compatibility
Support current versions of Chrome, Edge and Firefox.

### Responsiveness
Support desktop, laptop, tablet and mobile screens.

### Maintainability
Use modular code, documented configuration and tests.

## 8. Complaint Status Lifecycle
Statuses:
- `SUBMITTED`
- `UNDER_REVIEW`
- `IN_PROGRESS`
- `RESOLVED`
- `REJECTED`
- `CLOSED`

Typical workflow: `SUBMITTED → UNDER_REVIEW → IN_PROGRESS → RESOLVED → CLOSED`. A complaint may be rejected after review with a mandatory reason. Define valid transitions explicitly. A closed complaint must not be silently reopened; any reopening process must be explicitly implemented and recorded. Every transition creates a history record.

## 9. Future AI Requirements
### AI-01 Complaint Classification
Suggest a category from text or an image. Evaluate with a labelled dataset and allow human correction.

### AI-02 Duplicate Detection
Suggest potentially similar reports using text, location, time and optionally image similarity. Do not automatically delete or merge reports.

### AI-03 Severity Assistance
Provide advisory Low/Medium/High/Critical suggestions based on available evidence. Administrators must be able to override suggestions.

### AI-04 Hotspot Detection
Identify geographical areas with concentrations of similar reports.

### AI-05 Predictive Analytics
Analyse historical data only when sufficient reliable records exist. Clearly label predictions as estimates.

## 10. Privacy and Data Protection
Collect only necessary information. Explain location permission requests and retain manual address entry. Restrict private complaint and image access. Avoid unnecessary image metadata. Define suitable retention, deletion and access procedures. Do not expose personal information in public map popups.

## 11. Project Limitations
The initial version is an independent academic reporting application. It does not guarantee municipal action, automatically submit reports to BMC/MCGM, or independently verify physical repairs. Maps and external services may require internet access. AI is not required for core operation.

## 12. Semester 1 Acceptance Criteria
The MVP is functional when:
1. Citizens can register, log in and log out.
2. Citizens can submit complaints.
3. Valid photographs are uploaded and served securely.
4. Each complaint receives a unique reference.
5. Complaint information is persisted.
6. Citizens can view only their own complaints.
7. Citizens can view status and history.
8. Administrators can authenticate securely.
9. Administrators can view and filter all complaints.
10. Administrators can update status and add remarks.
11. Status changes are recorded in history.
12. Dashboard statistics are database-driven.
13. Access restrictions work correctly.
14. The app runs without critical errors.

## 13. Expected Outcome
A working web-based civic issue reporting and tracking system with structured complaint records, transparent application-level tracking and a foundation for future intelligent civic analytics.
