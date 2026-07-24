# Lazarus ITS v2 Changelog

## Phase 1 — Reliability & Data Protection

### 2026-07-04
- Improved mobile responsiveness.
- Increased touch targets and font sizes.
- Added responsive form styling.
- Improved card spacing and readability.
- Validated daily log entry workflow on Android.

### 2026-07-04

### Mobile Interface
- Improved responsive mobile layout.
- Added viewport support.
- Increased mobile font sizes.
- Increased touch target sizes.
- Improved spacing throughout the application.
- Added full-width form controls.
- Improved responsive log cards.
- Fixed mobile browser scaling behavior.

### Networking
- Enabled Flask LAN access using `host="0.0.0.0"`.
- Successfully tested daily logging from Android over local Wi-Fi.
- Resolved mobile connection issue caused by Windows network profile being set to Public.

### Data Protection
- Added automatic SQLite backup system.
- Backups stored in `database/backups/`.
- Changed backup strategy to maintain one updated backup per day.
- Added `.gitignore` entries to exclude SQLite databases, backups, exports, and local environment files from Git.

### Data Export
- Added CSV export service.
- Added `/export/daily-logs` route.
- Successfully exported daily logs to CSV.
- Verified CSV downloads correctly through the browser.

### Development Workflow
- Reviewed project architecture.
- Confirmed clean separation of:
  - Flask routes
  - Services
  - Database
  - Templates
- Established project review workflow using ZIP snapshots.
- Added CHANGELOG maintenance to the standard development process.

## Current Status

Completed:
- Flask application
- SQLite persistence
- Daily logging
- Responsive mobile interface
- Local network access
- Automatic SQLite backups
- CSV export
- Git version control
- GitHub repository

Current Priority:
- Input validation
- CRUD improvements (Edit/Delete)
- Continue Phase 1 reliability work

Deferred:
- Reports
- Dashboards
- Pattern detection
- AI
- Dossiers
- Memory retrieval
- Agents

### 2026-07-04

### Input Validation

- Added server-side validation service (`services/validation.py`).
- Required daily log date before submission.
- Validated Energy, Mood, and Stomach values as numeric.
- Restricted Energy, Mood, and Stomach values to a range of 1–10.
- Prevented invalid entries from being written to SQLite.
- Preserved form values after validation errors to improve usability.
- Added custom validation error display to the daily log page.
- Styled validation messages to match the Lazarus dark theme.

### Browser Validation

- Added HTML5 validation using:
  - `required`
  - `type="number"`
  - `min`
  - `max`
- Mobile browsers now provide immediate feedback before submitting invalid forms.

### Reliability

Lazarus now validates data at two levels:

- Browser (client-side)
- Flask (server-side)

This improves data integrity while maintaining a user-friendly workflow.