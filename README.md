# Royal Pixels — Photography Portfolio & Booking

Django-served photography studio site: portfolio, packages, booking, and contact — black, white, and gold aesthetic.

| | |
|---|---|
| **Live demo** | *[Add Render / Railway URL after deploy]* |
| **Repo** | [github.com/Kamo2330/RoyalPixels](https://github.com/Kamo2330/RoyalPixels) |
| **License** | [MIT](LICENSE) |

---

## Problem it solves

Photographers lose leads when clients have to dig through Instagram DMs or a static one-page site with no clear packages or booking path. **Royal Pixels** gives a studio a focused web presence: show work, list services, and capture session requests in one responsive flow.

---

## What I built

Solo-built product UI + Django wiring:

- Multi-page studio experience (home, about, portfolio, services, bookings, testimonials, blog, contact)
- Black / white / gold brand system with sticky nav and logo support
- Booking and contact page templates ready for form wiring
- Django project that serves pages, static assets, and admin entrypoint
- Environment-based settings, WhiteNoise-ready static files, Render blueprint
- Smoke tests for every public route

---

## Tech stack

| Layer | Choice |
|-------|--------|
| Backend | Python, Django 5 |
| Frontend | HTML, CSS (templates + static) |
| Database | SQLite (local only; not committed) |
| Static files | WhiteNoise |
| Deploy | Render / Railway / any WSGI host (Gunicorn) |

> For a stronger full-stack portfolio piece, see **Qasha** or **Camp** (Next.js + Django REST + PostgreSQL). This repo keeps the original Royal Pixels studio UX.

---

## Features

- Home hero with portfolio / book CTAs
- About page for studio story
- Portfolio gallery page (category-ready)
- Services / packages presentation
- Bookings page for session requests
- Testimonials and blog list pages
- Contact page with social placeholders
- Responsive layout shared via `base.html`

---

## Screenshots

| Home | Portfolio | Bookings |
|:---:|:---:|:---:|
| ![Home](docs/screenshots/home.svg) | ![Portfolio](docs/screenshots/portfolio.svg) | ![Bookings](docs/screenshots/bookings.svg) |

Replace these SVG placeholders with real PNG captures from `http://127.0.0.1:8000/` when you can.

---

## Setup instructions

### Prerequisites

- Python 3.11+

### Install and run

```bash
git clone https://github.com/Kamo2330/RoyalPixels.git
cd RoyalPixels

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env          # Windows
# cp .env.example .env          # macOS / Linux

python manage.py migrate
python manage.py runserver
```

Open **http://127.0.0.1:8000/**  
Admin: **http://127.0.0.1:8000/admin/** (after `createsuperuser`)

> Stop any other project on port 8000 first, or this site will not show.

---

## Environment variables

Copy `.env.example` → `.env`:

| Variable | Purpose | Example |
|----------|---------|---------|
| `SECRET_KEY` | Django secret (required in production) | random long string |
| `DEBUG` | Debug mode | `True` locally / `False` on Render |
| `ALLOWED_HOSTS` | Hostnames allowed to serve the app | `localhost,127.0.0.1,your-app.onrender.com` |

Optional UI tweaks (in code, not env):

- Brand colors: `templates/base.html` / `static/css/styles.css` (`--gold`, `--black`)
- Logo: `static/images/logos/logo.svg` (or replace with `logo.png`)
- Contact / social links: `templates/base.html`, `templates/contact.html`

---

## Running tests

```bash
python manage.py test website
```

---

## Deployment

### Render

1. Connect this GitHub repo in [Render](https://render.com)
2. Use `render.yaml`, or create a **Web Service**:
   - **Build:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - **Start:** `gunicorn RoyalPixels.wsgi --bind 0.0.0.0:$PORT`
3. Set `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS=your-service.onrender.com`
4. Paste the live URL into the table at the top of this README

### Railway / Fly.io

Same build/start commands. Set the same environment variables.

---

## Project structure

```
RoyalPixels/
├── RoyalPixels/          # Django project (settings, urls, wsgi)
├── website/              # App (views, urls, tests)
├── templates/            # HTML pages
├── static/               # CSS, images, logos
├── docs/screenshots/     # README screenshot placeholders
├── .env.example
├── requirements.txt
├── render.yaml
├── LICENSE
└── README.md
```

---

**Royal Pixels** — Capturing Royal Moments with Pixel Perfection
