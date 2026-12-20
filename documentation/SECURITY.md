# SECURITY POLICY AND IMPLEMENTATION DOCUMENT
# CivicEye – Web Application Security Architecture

## 1. Introduction
CivicEye collects citizen names, email addresses, password hashes, complaint descriptions, photographs, addresses, coordinates, complaint history and administrative remarks. It must protect this information against unauthorised access, malicious requests, data manipulation, information leakage and common web vulnerabilities.

This document defines security architecture, implementation requirements and testing procedures.

## 2. Security Objectives
### Confidentiality
Only authorised users can access sensitive information. Citizens see only their own private complaints. Passwords are never stored in plaintext. Private images are not publicly accessible.

### Integrity
Unauthorised users cannot modify records. Citizens cannot change administrator-controlled statuses or another person's complaint. Status history records changes accurately.

### Availability
Use rate limiting, resource restrictions, backups, error handling and monitoring to reduce abuse and downtime.

### Accountability
Record important login, admin and security events. Do not log passwords, tokens or unnecessary personal information.

## 3. SSL/TLS and Secure Communication
- Production communication must use HTTPS.
- Use TLS 1.2 or TLS 1.3; prefer TLS 1.3 where supported.
- Do not use obsolete SSL or TLS 1.0/1.1.
- Use a valid certificate from a trusted CA, such as Let's Encrypt or a hosting-managed certificate.
- Keep certificates renewed and correctly configured.
- Redirect HTTP to HTTPS.
- Verify no mixed-content warnings.
- Configure HSTS only after HTTPS is correctly deployed; include subdomains only when all relevant subdomains support HTTPS.

Configure session cookies appropriately:
- `Secure=True` in production.
- `HttpOnly=True`.
- `SameSite=Lax` or `Strict`, according to application needs.
- Set sensible session lifetime and invalidate sessions on logout.

## 4. Cross-Site Scripting (XSS)
XSS occurs when attacker-controlled content is interpreted as executable HTML or JavaScript in another user's browser.

### Jinja2
Keep autoescaping enabled for HTML templates. Render untrusted text normally:
```jinja2
{{ complaint.description }}
```
Do not use `|safe` on untrusted content.

### Context-Aware Encoding
Use correct encoding for HTML text, attributes, JavaScript and URL contexts. Do not concatenate untrusted input into executable code.

### JavaScript
Avoid `eval()`, `new Function()` with untrusted strings, untrusted `innerHTML` and inline event handlers containing user data. Prefer `textContent`, safe DOM APIs and JSON serialization.

### Content Security Policy
Set a CSP response header. A starting policy might be:
```text
default-src 'self';
base-uri 'self';
object-src 'none';
frame-ancestors 'none';
form-action 'self';
script-src 'self';
style-src 'self';
img-src 'self' data: https:;
connect-src 'self';
upgrade-insecure-requests;
```
Adjust for approved map tiles, fonts and libraries. Prefer external scripts/styles. Use nonces or hashes when inline code is unavoidable; do not broadly allow unsafe inline execution.

Test with harmless input such as `<script>alert('XSS Test')</script>` and verify it is displayed safely, not executed.

## 5. CSRF Protection
Use Flask-WTF CSRF protection. Every state-changing form/request must include and validate a CSRF token. Protect complaint submission, account changes, admin status updates and other state-changing actions. Do not use GET for destructive actions. Reject missing or invalid tokens safely. Do not disable CSRF to work around errors.

## 6. SQL Injection and Database Security
Use SQLAlchemy ORM for normal operations. Never build SQL by concatenating user input.

Safe ORM example:
```python
Complaint.query.filter_by(reference_number=reference).first()
```

Unsafe pattern to avoid:
```python
query = "SELECT * FROM users WHERE email = '" + email + "'"
```

If raw SQL is necessary, parameterise it:
```python
db.session.execute(
    text("SELECT * FROM users WHERE email = :email"),
    {"email": email}
)
```

Validate data type, length, allowed values, email, category, reference format, coordinates and status on the server. Use primary/foreign keys, unique constraints, NOT NULL constraints and appropriate indexes.

### Database Account Security
For production PostgreSQL:
- Use a dedicated application account.
- Grant only necessary permissions.
- Never use a superuser account for the app.
- Restrict network access.
- Use strong credentials and rotate compromised credentials.
- Encrypt database connections where appropriate.

### SQLite
Store the database under `instance/`, not `static/`. Prevent web-server access and protect backups.

### Backups
Store backups securely, restrict access, encrypt where appropriate, define retention and test restoration regularly.

## 7. Malicious Payload and Injection Testing
Test only systems owned by the project team or explicitly authorised for testing.

Harmless SQL injection test strings for a controlled local test environment:
```text
' OR '1'='1
' OR 1=1 --
admin' --
```
Expected: no authentication bypass, query manipulation or data exposure.

XSS test:
```html
<script>alert('Test')</script>
```
Expected: script is not executed.

Path traversal patterns:
```text
../
..\\
../../
```
Expected: no access outside the permitted upload directory.

Test oversized files, invalid image content, renamed executable files, HTML renamed as images, corrupted files and double extensions. Reject invalid uploads; never execute or overwrite application files.

## 8. Authentication Security
- Use a maintained password-hashing function such as Werkzeug's `generate_password_hash()` and `check_password_hash()`.
- Never store plaintext passwords or invent a custom hash algorithm.
- Set reasonable password length limits and confirmation during registration.
- Rate-limit repeated failed login attempts.
- Use generic login errors to reduce account enumeration.
- Protect sessions with secure settings, expiry and logout invalidation.
- Provision administrator accounts through a controlled CLI/setup process.
- Never expose a public admin role selector or hardcoded production credentials.

## 9. Authorisation and RBAC
Initial roles: `CITIZEN` and `ADMIN`.

### Citizen permissions
Citizens may manage their own account, submit complaints and view their own complaints/history. They cannot view another citizen's private complaints, change statuses, access admin pages or manage other users.

### Administrator permissions
Administrators may access the admin dashboard, review permitted complaints, update status, add remarks and view analytics.

### Enforcement
Perform server-side permission checks on every protected route and action. Hiding a button is not security. Verify complaint ownership by comparing the record's `user_id` with the authenticated user's ID. Return an appropriate 403 or 404 for unauthorised access.

### Rule-Based Controls
- Citizens access only reports they own.
- Only authorised admins update status.
- Rejection requires a reason.
- Status transitions must follow permitted rules.
- Closed complaints cannot be changed through ordinary citizen actions.
- Admin actions are recorded.

Future roles such as reviewer, field officer or analyst should only be introduced when required.

## 10. Client-Server and HTTP Security
- Use HTTPS in production.
- Never trust frontend validation alone.
- Validate form fields, IDs, status, coordinates, files, query parameters and request methods on the server.
- For future APIs, authenticate and authorise every protected operation, validate JSON, limit request size and use appropriate HTTP status codes.
- Do not expose unrestricted database models or private records.

Recommended response headers:
```text
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Content-Security-Policy: [appropriate policy]
Strict-Transport-Security: [HTTPS-only production policy]
```
Consider a suitable Permissions-Policy. Test headers against legitimate app resources.

## 11. File Upload and Image Security
Initially accept JPEG/JPG, PNG and WEBP. Enforce a maximum 5 MB per image. Validate actual content and image readability, not only extension or browser MIME type. Generate random filenames; never trust user-supplied paths. Store outside public static directories and serve through authorised routes. Use Pillow for safe verification/processing. Remove unnecessary EXIF metadata where practical. Images may reveal faces, vehicle registration plates, private property and location metadata; protect them accordingly.

## 12. Input Validation and Data Sanitisation
Treat all user input as untrusted. Validate full name, email, password, complaint title, description length, category allowlist, coordinate ranges, image content, status allowlist and reference format. Use server-side validation, context-appropriate output encoding and field length limits. Do not indiscriminately strip characters; validate according to the field's purpose.

## 13. Other Common Vulnerabilities
### Broken Access Control
Enforce ownership and role checks on every resource and action.

### SSRF
If URL-based imports are ever added, validate destinations and block internal, loopback, link-local and cloud metadata destinations. Avoid URL imports unless required.

### Clickjacking
Use `X-Frame-Options: DENY` and CSP `frame-ancestors 'none'` unless a documented embedding use case requires otherwise.

### Open Redirects
Never redirect to arbitrary user-provided URLs. Use trusted internal destinations or validate targets.

### Security Misconfiguration
Do not expose debug mode, stack traces, `.env`, default credentials, database files, development endpoints or unnecessary ports in production.

### Denial of Service / Resource Abuse
Use rate limits, request and upload size limits, pagination, timeouts where appropriate and monitoring. Protect expensive endpoints.

### Dependency Risk
Use maintained dependencies, scan for known vulnerabilities and remove unnecessary packages.

## 14. Secrets and Configuration
Keep Flask secret keys, database credentials, API keys and service tokens in environment variables or an appropriate secrets manager. Commit only `.env.example` with variable names and no real values. Add `.env` to `.gitignore`. Use separate development and production configurations. Rotate compromised secrets.

## 15. Logging, Monitoring and Audit
Log application errors, authentication failures, access-control failures, unexpected exceptions and important administrative operations. For admin audit events, record actor, action, relevant record, timestamp and previous/new values where appropriate. Never log passwords, session cookies, tokens or secret keys. Restrict log access and define retention.

## 16. Vulnerability Assessment and Security Testing
Perform security testing during development and before deployment.

### SAST
- Bandit for Python security checks.
- Ruff for linting/code quality.
- Semgrep for configurable static security rules.

Review hardcoded secrets, unsafe functions, risky SQL construction and unsafe file operations.

### DAST
- OWASP ZAP.
- Burp Suite Community Edition.

Use against local development or an explicitly authorised test deployment. Inspect headers, authentication, sessions, access control, forms, XSS, CSRF, SQL injection and uploads.

### Dependency Scanning
Install and run:
```powershell
python -m pip install pip-audit
python -m pip_audit
```
Review findings, update affected dependencies and run regression tests.

### Manual Testing
Test citizen-to-citizen access, admin route protection, status update permissions, invalid uploads, missing CSRF tokens, malicious inputs, session behaviour and information leakage.

### Severity and Remediation
Classify findings as Critical, High, Medium, Low or Informational using a consistent risk method. For each finding:
1. Identify and reproduce in an authorised test environment.
2. Record affected route/component/query.
3. Determine root cause.
4. Fix source code or configuration.
5. Repeat the original test.
6. Run regression tests.
7. Record remediation.
8. Verify the weakness is addressed.

A disappearing error message does not prove a vulnerability is fixed.

## 17. Security Checklist
### Authentication
- [ ] Passwords are hashed.
- [ ] Login credentials are validated.
- [ ] Failed login attempts are rate-limited.
- [ ] Logout invalidates session.
- [ ] Public registration cannot create admins.
- [ ] Passwords are not logged.

### Authorisation
- [ ] Citizens access only their own complaints.
- [ ] Citizens cannot access admin pages.
- [ ] Admin routes have server-side checks.
- [ ] Complaint ownership is verified.
- [ ] Status changes require admin permission.
- [ ] Rejection requires a reason.

### Web Security
- [ ] HTTPS is enabled in production.
- [ ] HTTP redirects to HTTPS.
- [ ] Secure cookies are configured.
- [ ] CSRF protection is enabled.
- [ ] XSS output encoding is implemented.
- [ ] CSP and security headers are configured.
- [ ] Debug mode is disabled in production.

### Database
- [ ] ORM/parameterised SQL is used.
- [ ] Credentials are not hardcoded.
- [ ] Database files are not publicly accessible.
- [ ] Constraints and indexes are implemented.
- [ ] Backups are protected.
- [ ] Restoration has been tested.

### Uploads
- [ ] File extension and content are validated.
- [ ] File size is restricted.
- [ ] Random filenames are generated.
- [ ] Files are stored outside public static paths.
- [ ] Unauthorised access is prevented.
- [ ] Unnecessary metadata is removed where practical.

### Assessment
- [ ] SQL injection tests performed.
- [ ] XSS tests performed.
- [ ] CSRF tests performed.
- [ ] Access-control tests performed.
- [ ] Path traversal tests performed.
- [ ] Upload tests performed.
- [ ] Dependency scan performed.
- [ ] Static and dynamic security tests performed.
- [ ] Findings fixed and retested.

## 18. Recommended Security Tools
| Security Area | Tool |
|---|---|
| HTTPS/TLS | Let's Encrypt or trusted CA |
| Password hashing | Werkzeug |
| Authentication | Flask-Login |
| CSRF | Flask-WTF |
| Database | SQLAlchemy ORM |
| Image validation | Pillow |
| Rate limiting | Flask-Limiter |
| Static analysis | Bandit |
| Code quality | Ruff |
| Dependency scan | pip-audit |
| Dynamic testing | OWASP ZAP |
| Manual testing | Burp Suite Community |
| Secrets | Environment variables |

Review current versions and tool licences before use.

## 19. Security Implementation Stages
### Before Development
Define sensitive data, roles, permissions, database relationships and secure file storage.

### During Development
Implement password hashing, authentication, RBAC, CSRF, XSS-safe rendering, parameterised queries, validation, secure uploads, session protection and audit logs.

### After Core Development
Run static analysis, dependency scans, vulnerability assessment, permission tests, malicious input tests, header checks and backup restoration tests.

### Before Deployment
Configure HTTPS, disable debug, remove development credentials, configure cookies, restrict database access, review file permissions and verify all critical fixes.

### After Deployment
Monitor logs, update dependencies, review unusual login activity, maintain backups, renew certificates and reassess vulnerabilities periodically.

## 20. Responsibilities of Claude Code
1. Never store plaintext passwords.
2. Never hardcode production secrets.
3. Never concatenate untrusted input into SQL.
4. Never disable CSRF to fix a form error.
5. Never render untrusted HTML using Jinja2 `safe`.
6. Never trust frontend validation alone.
7. Never allow citizens to access other citizens' complaints.
8. Never rely on hidden buttons for authorisation.
9. Never allow public admin registration.
10. Never store uploads in unrestricted public directories.
11. Never expose database files through static routes.
12. Never enable debug mode in production.
13. Always enforce server-side permissions.
14. Always validate uploaded files.
15. Always protect state-changing requests.
16. Always use safe database operations.
17. Always provide safe error messages.
18. Always test security-sensitive functionality.
19. Always review dependencies.
20. Explain security decisions in beginner-friendly language.

For every security feature, explain the vulnerability, mechanism, changed files, operation and test procedure. Do not claim the application is completely secure merely because a scanner reports no findings.

## 21. Final Security Objective
CivicEye must follow secure-by-design principles throughout planning, architecture, development, testing, deployment and maintenance.

**Final principle: Never trust user input, never expose sensitive information, never assume a user has permission, and never deploy without security testing.**
