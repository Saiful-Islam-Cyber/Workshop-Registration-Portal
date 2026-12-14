# Workshop Registration Portal

**Submitted by:** Md. Saiful Islam  
**Course:** Web Development with Python & Django  
**GitHub Repository:** https://github.com

## Overview

This is a web application built using Django and SQLite where visitors can browse upcoming technical workshops, check full details, register without creating an account, and track their application status using a unique reference ID. Staff members can log into the Django admin panel to add or update workshops and manage participant registrations.

## Tech Stack

- **Backend:** Python, Django 5
- **Database:** SQLite
- **Frontend:** HTML5, CSS3, Django Templates

## Features

- **Workshop Catalog:** Displays available workshops (3 per page) with live status badges (Open/Closed), case-insensitive search by title or workshop code, and persistent pagination across search results.
- **Workshop Details:** Dedicated page for each workshop showing schedule, duration, venue, description, and a direct registration button that pre-selects the workshop on the form.
- **Public Registration:** Server-validated registration form with models.PROTECT integrity so workshops with existing applicants cannot be accidentally deleted.
- **Custom Reference IDs:** Automatically generates a unique 12-character uppercase ID (e.g., REG-A7C9D2F1) upon submission and redirects to a safe confirmation page.
- **Status Lookup:** Allows applicants to check their registration status (Pending, Confirmed, or Cancelled) using either uppercase or lowercase reference IDs.
- **Admin Management:** Customized Django admin interface with search, status/workshop filters, read-only reference fields, inline registration views under each workshop, and quick status updates.

## Project Structure

```text
Workshop-Registration-Portal/
├── config/                                  # Project settings, root URLs, and WSGI config
├── workshops/                               # Main application (models, views, forms, admin, URLs)
│   ├── management/commands/                 # Custom seed_data command for demo records
│   ├── migrations/                          # Database migration files
│   ├── static/workshops/                    # CSS stylesheet
│   └── templates/workshops/                 # HTML templates
├── Screenshots-Workshop-Registration-Portal.pdf
├── db.sqlite3                               # SQLite database
├── manage.py
├── requirements.txt
└── README.md
```

## Setup & Installation

1. **Clone the repository** and open a terminal inside the root directory:
   ```bash
   git clone https://github.com
   cd Workshop-Registration-Portal
   ```

2. **Create and activate a virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

## Loading Sample Data & Running the Server

1. **Populate demonstration data** (adds 7 workshops—including 4 Python workshops and 1 closed workshop—along with 3 sample registrations):
   ```bash
   python manage.py seed_data
   ```
   *(Sample IDs for testing status lookup: REG-1111AAAA, REG-2222BBBB, REG-3333CCCC)*

2. **Create an admin account** (if needed):
   ```bash
   python manage.py createsuperuser
   ```

3. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

4. Open http://127.0.0 in your browser.

## Application Routes

| Method | Route | Description |
| :--- | :--- | :--- |
| GET | / | Workshop catalog with search and pagination |
| GET | /?q=python&page=2 | Paginated search results |
| GET | /workshops/<int:pk>/ | Detailed view of a single workshop |
| GET | /register/ | Empty public registration form |
| GET | /register/?workshop=<id> | Registration form with selected workshop pre-filled |
| POST | /register/ | Validates and saves a new registration |
| GET | /register/success/<str:registration_id>/ | Registration confirmation page |
| GET | /registration-status/ | Status lookup form |
| POST | /registration-status/ | Validates reference ID and displays current status |
| GET | /admin/ | Django administration panel |
