# Event Horizon — Event Management

Full-stack web application built with **Django** for creating, organizing, and tracking events, featuring user authentication, a dashboard with real-time summary metrics, live search, and a responsive dark-mode interface.

**[Live Demo on Render](https://rafael-reis-sistema-django.onrender.com)**

---

## About the Project

**Event Horizon** started as an academic Django web development project and was refactored into a complete application focused on usability, security, and a modern SaaS-inspired interface. It replaces native browser alerts and unprotected routes with Django `messages` feedback, form validation, CSRF protection on critical actions, and a custom stylesheet built in pure CSS (no Bootstrap CDN dependency).

> **Screenshots:** replace this note with screenshots of your login page and events dashboard.
> ```markdown
> ![Login Page](docs/login.png)
> ![Events Dashboard](docs/dashboard.png)
> ```

---

## Features

### Authentication & Accounts
- User registration with required-field validation, minimum 6-character password enforcement, password confirmation, and case-insensitive uniqueness checks for username and email.
- Form input preservation when validation fails on login or registration.
- Show/hide password toggle on authentication forms.
- Automatic redirect to the dashboard for already authenticated users.
- Route protection via `@login_required` (`LOGIN_URL = 'index'`) and `POST`-only logout protected with a CSRF token.

### Event Management (CRUD)
- **Summary dashboard** displaying total events, upcoming events, past events, and a highlight card for the next scheduled event.
- **Chronological listing** ordered by date and time with dynamic status badges (`Hoje` / Today, `Próximo` / Upcoming, `Realizado` / Past).
- **Live search** by event name or location and **status filters** (`Todos` / All, `Próximos` / Upcoming, `Realizados` / Past).
- **Create & edit forms** with proper date (`YYYY-MM-DD`) and time (`HH:MM`) formatting.
- **Safe deletion** via CSRF-protected `POST` request with a confirmation modal.
- **User feedback** powered by Django's `messages` framework with dismissible alerts and a friendly empty state.
- **Error handling** with `get_object_or_404` for nonexistent event IDs.

### Interface & Design
- Dark theme (**Event Horizon**) featuring subtle ambient gradients, translucent surfaces, `Inter` typography, and inline SVG icons.
- Responsive layout tailored for desktop, tablet, and mobile screens.

---

## Tech Stack

- **Back-end:** Python 3, Django
- **Database:** SQLite (`db_eventos.db`)
- **Front-end:** HTML5, CSS3 (`static/css/styles.css`), vanilla JavaScript
- **Production & Deployment:** Gunicorn, WhiteNoise, Render

---

## Project Structure

```text
├── apps/
│   ├── eventos/                # Event CRUD, forms, views, and templates
│   │   ├── templates/
│   │   │   ├── includes/       # header.html, footer.html, and form.html
│   │   │   └── ...             # base_eventos, home, create/edit, and success pages
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── urls.py
│   │   └── views.py
│   └── login/                  # Authentication, registration, and brand logo
│       ├── static/img/         # blackhole.png
│       ├── templates/          # base_login, index, novo_usuario, and success page
│       ├── urls.py
│       └── views.py
├── config/                     # Global settings, URLs, and WSGI entrypoint
├── static/css/styles.css       # Global stylesheet
├── db_eventos.db               # SQLite database
├── manage.py
└── requirements.txt
```

---

## Running Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/rafaelreisfg/](https://github.com/rafaelreisfg/)<repository-name>.git
   cd <repository-name>
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   ```
   - **Windows (PowerShell):**
     ```powershell
     venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations and start the development server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. Open `http://127.0.0.1:8000/` in your browser, create an account, and start managing events.

---

## Deployment on Render

The project is configured for production deployment using `WhiteNoise` and `Gunicorn`.

- **Build Command:**
  ```bash
  pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate
  ```
- **Start Command:**
  ```bash
  gunicorn config.wsgi:application
  ```
- **Environment Variables:**
  - `SECRET_KEY`: dedicated secret key for production.
  - `DEBUG`: optional (defaults to `False` when the `RENDER` environment variable is set by Render).
  - `RENDER_EXTERNAL_HOSTNAME`: automatically populated by Render and added to `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.

> **Persistence note:** because the app uses SQLite on Render's ephemeral filesystem (free tier), any users or events created on the live site revert to the initial state of `db_eventos.db` after restarts or new deploys.

---

## Future Improvements

- Migrate the production database to PostgreSQL (Neon, Supabase, or Render Postgres) for persistent storage.
- Scope events to their owning user so each account has an isolated schedule.
- Add pagination and configurable sorting to the events table.
- Write automated tests covering authentication and CRUD flows.

---

## Author

Developed by **Rafael Reis** — [GitHub](https://github.com/rafaelreisfg)
