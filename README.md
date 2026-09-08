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
- Sample cameraman portfolio with diverse mixed-race imagery (weddings, portraits, events, product, lifestyle)
- Category filters, lightbox zoom, and home “Featured Work” strip
- Custom `runserver` that picks a free port if Windows has reserved 8000, then opens the browser
- Booking and contact page templates ready for form wiring
- Environment-based settings, WhiteNoise-ready static files, Render blueprint
- Smoke tests for every public route

---

## Tech stack

| Layer | Choice |
|-------|--------|
| Backend | Python, Django 5 |
| Frontend | HTML, CSS, vanilla JavaScript |
| Database | SQLite (local only; not committed) |
| Static files | WhiteNoise |
| Deploy | Render / Railway / any WSGI host (Gunicorn) |

> For a stronger full-stack portfolio piece, see **Qasha** or **Camp** (Next.js + Django REST + PostgreSQL). This repo keeps the original Royal Pixels studio UX.

---

## Features

- Home hero with portfolio / book CTAs + featured gallery strip
- Portfolio gallery with **9 sample photos**, category filters, and lightbox
- Diverse sample talent so the studio looks ready for any client market
- About, services / packages, bookings, testimonials, blog, contact
- Responsive layout shared via `base.html`
- `python manage.py runserver` picks a free port and opens this site in the browser

---

## Screenshots

| Home | Portfolio | Bookings |
|:---:|:---:|:---:|
| ![Home](docs/screenshots/home.svg) | ![Portfolio](docs/screenshots/portfolio.svg) | ![Bookings](docs/screenshots/bookings.svg) |

Replace these SVG placeholders with real PNG captures from `http://127.0.0.1:8000/` when you can. Sample portfolio photos live in `static/images/portfolio/`.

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

The custom runserver command picks a port Windows will allow (8000 if free, otherwise 9000/7000/5000/4000), starts this app, and opens that URL in your browser.

No Docker is required. The site uses SQLite locally.

- Portfolio: **http://127.0.0.1:8000/portfolio/**
- Admin: **http://127.0.0.1:8000/admin/** (after `createsuperuser`)

Use `--no-browser` if you do not want the browser to open automatically.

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
- Portfolio samples: replace files in `static/images/portfolio/` and update `website/views.py` (`PORTFOLIO_ITEMS`)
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
├── RoyalPixels/                 # Django project (settings, urls, wsgi)
├── website/                     # App (views, urls, tests, custom runserver)
├── templates/                   # HTML pages
├── static/
│   ├── css/styles.css
│   └── images/
│       ├── logos/
│       └── portfolio/           # Sample cameraman portfolio photos
├── docs/screenshots/            # README screenshot placeholders
├── .env.example
├── requirements.txt
├── render.yaml
├── LICENSE
└── README.md
```

---

**Royal Pixels** — Capturing Royal Moments with Pixel Perfection
