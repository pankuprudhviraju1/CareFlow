# CareFlow HMS

A secure, workflow-driven hospital operations platform built with Django. CareFlow coordinates patient registration, clinician schedules, appointment state, audit trails, and a safety-bounded care navigator.

![Django](https://img.shields.io/badge/Django-5.2-0c4b33) ![Security](https://img.shields.io/badge/security-audit_logged-167454) ![Tests](https://img.shields.io/badge/tests-automated-22c55e)

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000` and sign in with the superuser.

## What it demonstrates

- Authenticated clinical-operations dashboard
- Validated patient registration and appointment scheduling
- Database constraint preventing clinician double-booking
- Protected deletion semantics for clinical records
- Immutable audit events for sensitive mutations
- Rule-based NLP care navigator with explicit emergency escalation and no diagnostic claims
- CSRF protection, secure headers, HTTP-only sessions, and environment-based settings
- Responsive, accessible UI designed for busy care teams

## Architecture

```mermaid
flowchart TB
  Staff[Authenticated staff] --> Django[Django views and forms]
  Django --> Policy[Validation and authorization]
  Policy --> Data[(Relational database)]
  Policy --> Audit[(Append-only audit events)]
  Staff --> Assistant[Safety-bounded navigator]
  Assistant --> Audit
```

## Safety and privacy

This portfolio application uses synthetic data only. The assistant provides operational navigation, never diagnosis. Emergency keywords trigger immediate escalation. A production deployment should add role-based access, field encryption, consent workflows, retention controls, encrypted backups, SSO/MFA, and jurisdiction-specific compliance review.

## Production roadmap

PostgreSQL, Celery reminders, role-based permissions, FHIR interoperability, encrypted document storage, OpenTelemetry, rate limits, and a patient portal.

## Author

Prudhvi Raju Panku — [GitHub](https://github.com/pankuprudhviraju1) · [LinkedIn](https://www.linkedin.com/in/p-prudhvi-raju/)

MIT License.
