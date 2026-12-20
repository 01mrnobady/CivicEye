# TECH STACK
# CivicEye – Technology Selection and Implementation

## 1. Overview
CivicEye uses a Python-based web application architecture. Technology choices prioritise free/open-source tools, beginner-friendly development, security, maintainability, scalability and Windows compatibility.

## 2. Backend
### Python
Primary language. It is readable, beginner-friendly and has a strong web, data and AI ecosystem.

### Flask
Handles HTTP requests, routes, sessions, forms, backend logic and template rendering. Use the application factory pattern and Blueprints.

### Flask-SQLAlchemy
Defines models, relationships and database operations through an ORM.

### Flask-Login
Manages authenticated sessions and login-required views. Role authorisation must be implemented separately.

### Flask-WTF
Provides form handling, validation and CSRF protection.

### Werkzeug
Provides password hashing utilities and secure web utilities.

## 3. Frontend
- **HTML5:** page structure.
- **CSS3:** layout, typography, colours and responsive styling.
- **JavaScript:** interactive behaviour and map interactions.
- **Bootstrap 5:** responsive grids and reusable components.
- **Jinja2:** server-rendered dynamic templates.

Do not require Node.js/npm for the initial frontend.

## 4. Database
### SQLite
Use initially: free, lightweight, no separate server and suitable for local academic development. Store the database under the Flask `instance/` directory, not in a public static folder.

### PostgreSQL
Consider for production or when concurrent usage and stronger database capabilities are needed.

### Initial Models
- User
- Complaint
- ComplaintUpdate

Add future models only when corresponding features are implemented.

## 5. Image Processing
Use Pillow for image verification, resizing, thumbnails and format handling. Validate actual content, enforce file-size limits, use random filenames and avoid unnecessary EXIF metadata.

## 6. Maps
Use Leaflet for interactive maps. Choose a suitable OpenStreetMap-compatible tile provider and comply with its attribution, terms and usage limits. Do not assume unlimited free tile usage. Store validated latitude/longitude and address information.

PostgreSQL with PostGIS may be considered later for advanced spatial queries.

## 7. Charts and Analytics
Use Chart.js for complaint counts by category/status and submission trends. Charts must be generated from actual database records, not fabricated values.

## 8. AI and Machine Learning
Possible later tools:
- **Scikit-learn:** baseline text classification, similarity, clustering and predictive models.
- **Pandas:** data cleaning and analysis.
- **NumPy:** numerical operations.
- **Open-source models:** image/text classification where licences, hardware and data permit.

Evaluate dataset availability, licence, hardware, inference speed and measured performance. Do not make a paid API mandatory.

## 9. Testing
Use pytest for authentication, complaint submission, database operations, access control, status transitions and upload validation. Add manual browser, usability and responsive testing.

## 10. Development Tools
- VS Code as the editor.
- Git for version control.
- GitHub for repository hosting.
- Python virtual environment for dependency isolation.

Windows PowerShell:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Never commit `.env`, credentials, private user data or unnecessary complaint photographs.

## 11. Deployment
Initially run locally. For production, use a suitable Python hosting platform, production WSGI server such as Waitress or a platform-supported server, PostgreSQL where appropriate, environment variables, HTTPS, secure cookies, persistent file storage and backups. Do not use Flask's development server in production. Check current hosting prices and limits.

## 12. Initial Dependencies
The initial `requirements.txt` may include:
```text
Flask
Flask-SQLAlchemy
Flask-Login
Flask-WTF
email-validator
python-dotenv
Pillow
pytest
```
Add packages only when needed and pin tested versions before release.

## 13. Technology Summary
| Area | Technology |
|---|---|
| Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| UI framework | Bootstrap 5 |
| Templates | Jinja2 |
| Initial database | SQLite |
| ORM | Flask-SQLAlchemy |
| Authentication | Flask-Login |
| Form security | Flask-WTF |
| Image processing | Pillow |
| Maps | Leaflet |
| Map tiles | Suitable OSM-compatible provider |
| Charts | Chart.js |
| Machine learning | Scikit-learn |
| Data analysis | Pandas, NumPy |
| Testing | pytest |
| Editor | VS Code |
| Version control | Git/GitHub |

## 14. Technology Evolution
- **Semester 1:** Flask, SQLite, Bootstrap, JavaScript, Pillow and pytest.
- **Semester 2:** Scikit-learn, Pandas, similarity methods and improved analytics.
- **Semester 3:** PostgreSQL/PostGIS where justified, forecasting, advanced spatial analysis and production monitoring.

## 15. Technical Principle
Do not introduce a technology merely because it is popular. Every dependency must solve a real requirement. Prefer a simple, reliable implementation over unnecessary complexity.
