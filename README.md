# Job Application Tracker

A full-stack Django web app to track job applications — companies applied to, status,
follow-up dates, and which resume version was used. Built to solve a real problem:
managing dozens of applications during an active job search without losing track of anything.

## Features

- **User authentication** — sign up, log in, log out (each user only sees their own data)
- **Dashboard** — live stats (total applications, applied/interview/offer counts) and a
  "follow-ups due" widget that flags applications you need to chase up
- **Full CRUD** on applications — add, view, edit, delete
- **Search & filter** — search by company/role, filter by status
- **Pagination** — list view paginated for scalability
- **Django Admin** — manage all data from `/admin/`
- **Clean, responsive dark-themed UI** — no frontend framework needed, pure CSS

## Tech Stack

- **Backend:** Python, Django (function-based views)
- **Database:** SQLite (dev) — easy to swap for PostgreSQL in production
- **Frontend:** Django Templates + plain CSS
- **Auth:** Django's built-in auth system

## Why function-based views?

This project intentionally uses **function-based views (FBVs)** instead of class-based
views, to clearly show the request/response logic line-by-line — useful both for learning
and for demonstrating fundamentals in interviews.

## Project Structure

```
job_tracker/
├── config/             # project settings, root URLs
├── tracker/
│   ├── models.py        # JobApplication model
│   ├── forms.py          # SignUpForm, JobApplicationForm
│   ├── views.py          # all function-based views
│   ├── urls.py           # app-level URL routes
│   ├── admin.py           # admin registration
│   └── templates/tracker/  # all HTML templates
├── manage.py
└── requirements.txt
```

## Setup & Run Locally

```bash
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for admin access
python manage.py runserver
```

Visit `http://127.0.0.1:8000/signup/` to create an account and start adding applications.

## Possible Future Enhancements

- REST API (Django REST Framework) for a mobile/SPA frontend
- Email reminders for follow-ups (Celery + cron)
- Resume file upload per application
- Export applications to Excel/CSV
- Deploy on Render/Railway with PostgreSQL

## Author

Boya Madhu — built as part of a Python full-stack portfolio project.
