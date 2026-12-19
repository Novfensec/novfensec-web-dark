# Novfensec (`novfensec-web-dark`)

Dark-mode Django portfolio for **Novfensec**, keeping the original 2020 palette (`#15202b`, `#0a3255`, `#235683`, `#17cc44`) with Bootstrap 5.3 dark mode, static export support, and free hosting configs.

Migrated and expanded from [`novfensec-web`](https://github.com/Novfensec/novfensec-web).

## Included Pages & Features

- **Home**: Hero, terminal card, 3-slide carousel, focus areas, featured projects, article link, and YouTube / Sponsors links.
- **Portfolio**: Filterable list of projects (`nth`, `ksproject`, `pybindcef`, `VideoNative`, `CarbonKivy`, `KvDeveloper`, `NfsBrowser-Desktop`, `coremlmath`, `NfsWebview`, `NfsBrowser`, `tkmodule`, `pypresplash`, plus older 2020-2022 projects), developer profile links, and sponsorship links.
- **About**: Background since 2020, core competencies (languages, domains, toolchains, frameworks), and timeline.
- **CV**: Print-ready resume at `/cv/` (also `/resume/`) with Awfer Tech ltd experience, CS50x certification, education, skills, projects, and a `Print / Save PDF` button.
- **Blog**: Static-friendly article pages, starting with the March 2022 *Building a Notepad Application with TkModule* post.
- **Contact**: Saves to SQLite when running Django directly. Uses `mailto:` (or optional `FORMSPREE_ENDPOINT`) in static builds.
- **Support / Donate**: `/sponsor/` (also `/support/` and `/donate/` on Django/Vercel) with GitHub Sponsors (`/github-sponsors`) and PayPal (`/paypal`), plus a bottom banner that visitors can hide for their browser session via `sessionStorage`.
- **Search**: Client-side `<dialog>` search (`/` or `Ctrl+K`) covering pages, projects, profiles, skills, and articles.
- **Theme Switch**: Dark/light toggle in the navbar backed by `localStorage` (dark default, light mode via `[data-bs-theme="light"]`, pre-paint inline script to prevent flash).
- **Auth & Legal**: Login, Sign Up, POST Logout, Django Admin, Privacy, Terms, and 400/403/404/500 pages.

Edit [`surface/data.py`](surface/data.py) to update projects, links, competencies, timeline entries, or blog posts.

## Local Development

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Run tests:

```bash
python manage.py test
```

## Static Export & Free Hosting

Export to `dist/`:

```bash
python build_static.py
```

For subpath hosting (such as a GitHub Pages project URL):

```bash
python build_static.py --base-path /novfensec-web-dark
```

### Vercel (Static CDN)

[`vercel.json`](vercel.json) is configured to install [`requirements-static.txt`](requirements-static.txt), run `python3 build_static.py`, and serve `dist/` with social redirects (`/github`, `/channel`, `/linkedin`, `/pypi`, etc.).

1. Import this repo in Vercel.
2. Optionally set `FORMSPREE_ENDPOINT` and `SITE_URL` in project environment variables.

### GitHub Pages

[`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml) builds and deploys `dist/` on push with automatic `--base-path` handling.

1. Push the repo to GitHub.
2. Go to **Settings -> Pages -> Build and deployment -> Source** and select **GitHub Actions**.

### Cloudflare Pages

1. Connect the repo in Cloudflare Pages.
2. Build command: `python3 -m pip install -r requirements-static.txt && python3 build_static.py`
3. Output directory: `dist`

## Free Live Django Hosting (SQLite + Admin + Auth)

### Render

[`render.yaml`](render.yaml), [`build.sh`](build.sh), and [`Procfile`](Procfile) are included.

1. Create a **Blueprint** on Render from this repo.
2. Update `SITE_URL` to your Render URL.
3. Note: Render free instances sleep when idle and use ephemeral disk for SQLite. Use an external Postgres DB or PythonAnywhere if you need persistent submissions.

### PythonAnywhere

1. Clone this repo on a free PythonAnywhere account.
2. Install `requirements.txt` in a virtualenv.
3. Run `python manage.py migrate` and `python manage.py collectstatic`.
4. Point WSGI to `nfsWEB.wsgi.application`, set `DJANGO_DEBUG=False` and `DJANGO_SECRET_KEY`, and map `/static/` to `staticfiles/`.
