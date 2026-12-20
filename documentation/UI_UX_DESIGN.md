# UI/UX DESIGN DOCUMENT
# CivicEye – User Interface and User Experience

## 1. Design Vision
Create a modern, professional and trustworthy interface communicating public awareness, transparency, responsibility, accessibility and simplicity. It must be understandable to users with limited technical experience.

## 2. Design Theme
Recommended direction: modern civic technology dashboard.

Suggested palette:
- Primary deep navy: `#17365D`
- Secondary civic blue: `#2878C8`
- Accent teal: `#18A6A6`
- Background light grey: `#F5F7FA`
- Cards white: `#FFFFFF`
- Text charcoal: `#252B33`

Status colours:
- Submitted: blue
- Under Review: orange
- In Progress: purple
- Resolved: green
- Rejected: red
- Closed: grey

Always include readable status text; never communicate status by colour alone.

## 3. Typography
Use Inter, Roboto or system UI. Keep text readable on mobile, with consistent heading sizes and spacing.

## 4. Global Navigation
### Public
Logo, Home, About, Report an Issue, Login and Register.

### Citizen
Dashboard, Report an Issue, My Complaints, Profile and Logout.

### Administrator
Dashboard, All Complaints, Analytics and Logout.

Only show permitted navigation items, but enforce permissions on the server as well.

## 5. Public Home Page
### Hero
Headline: **“See a Problem? Report It. Track It.”**

Supporting text: “Help make your neighbourhood better by reporting civic issues and following their progress.”

Primary CTA: “Report a Problem”
Secondary CTA: “Track My Complaints”

Unauthenticated users must be directed to login/registration before reporting.

### How It Works
1. Report an Issue.
2. Track Its Progress.
3. Follow Updates.

### Civic Issues
Show categories with simple icons: potholes, garbage, water leakage, drainage, streetlights and footpaths.

### Why CivicEye?
Explain centralised reporting, photo documentation, location information, complaint tracking and application-level status visibility. Do not imply official municipal integration.

### Footer
About, configured contact information, Privacy Policy, Terms of Use and academic project disclaimer.

## 6. Registration Page
Fields: full name, email, password and confirm password. Include validation, password visibility toggle, clear errors and link to login. Do not provide a public role selector.

## 7. Login Page
Fields: email and password. Include password visibility toggle, safe invalid-login feedback and registration link. Administrator privileges must not be selectable by public users.

## 8. Citizen Dashboard
Header: “Welcome to CivicEye” and user's name.

Summary cards:
- Total Complaints
- Submitted
- Under Review
- In Progress
- Resolved

All values must be calculated from the authenticated citizen's database records.

Recent complaints list:
- Reference number
- Title
- Category
- Date submitted
- Current status
- View Details action

Quick actions: Report a New Issue and View All Complaints.

## 9. Complaint Submission Page
Fields:
1. Complaint title.
2. Category.
3. Description.
4. Photograph upload.
5. Address.
6. Optional latitude.
7. Optional longitude.

Image interface: upload control, filename, preview, size information and validation errors.

Location: address input and optional “Use My Current Location” button. Ask for browser geolocation permission only after user action. Manual address entry must remain available.

Submit button: “Submit Complaint”. On success, display confirmation, unique reference and link to details. Prevent accidental duplicate submissions caused by repeated clicks.

## 10. My Complaints Page
Show the citizen's own complaints with search, status/category filters and pagination when needed. Each item displays reference, title, category, submission date, status and details action.

## 11. Complaint Details Page
Display reference, title, category, description, photograph, address, map location if available, submission date and current status.

### Status Timeline
Show events in chronological order, including timestamps and administrative remarks. Do not show future statuses as completed.

## 12. Administrator Dashboard
Summary cards: total, new, under review, in progress, resolved and rejected.

Charts using Chart.js:
- Complaint Status Distribution
- Complaint Categories
- Monthly Complaint Trends

Show recent complaints with reference, category, title, permitted citizen information, date, status and action. All statistics must be database-driven.

## 13. Administrator Complaint Management
Provide search, category/status/date filters and pagination. Details include complaint information, photograph, location, permitted citizen information and status history.

Status update controls must include a status selector and remarks field. Rejection requires a reason. Confirm before saving. Every change creates a history record.

## 14. Map Interface
Use Leaflet to display complaints with valid coordinates. Markers may show reference and category plus a link to authorised details. Do not expose private citizen information in public popups. Use clustering if needed and respect tile-provider terms.

## 15. Responsive Design
Support desktop, laptop, tablet and mobile. On small screens, use responsive tables/cards, accessible navigation, tap-friendly buttons, forms that fit the viewport and no horizontal overflow.

## 16. Accessibility
- Label every form input.
- Support keyboard navigation.
- Maintain readable contrast.
- Add alt text to meaningful images.
- Display validation errors clearly.
- Do not rely on colour alone.
- Use semantic HTML.

## 17. User Feedback
Provide clear feedback for successful registration/login, failed login, complaint submission, invalid uploads, form errors, status updates and unexpected errors. Do not expose internal stack traces.

## 18. Reusable Components
Create reusable navbar, footer, dashboard cards, status badges, complaint cards, form controls, tables, pagination, alerts and confirmation modals where appropriate.

## 19. Design Consistency
Keep colours, typography, button styles, card styles, spacing, border radius, icons and navigation consistent across pages.

## 20. Experience Goal
A first-time citizen should understand CivicEye, register, log in, report an issue, receive a reference and track progress. An administrator should securely log in, review reports, update statuses, add remarks and monitor real statistics. The experience must be simple, professional and reliable.
