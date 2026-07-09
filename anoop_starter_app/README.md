# Anoop Starter App

A minimal Frappe custom app shell for Frappe Cloud / Private Bench.

## What this includes

- Minimal Python package structure
- `hooks.py` with app metadata
- Optional install hooks
- A simple whitelisted API endpoint: `/api/method/anoop_starter_app.api.ping.ping`
- Empty `public`, `templates`, `www`, and `patches` folders for future extension

## Local development

From your `frappe-bench` folder:

```bash
bench get-app anoop_starter_app https://github.com/YOUR_ORG/anoop_starter_app.git
bench --site YOUR_SITE_NAME install-app anoop_starter_app
bench --site YOUR_SITE_NAME migrate
bench restart
```

Test the sample API endpoint:

```bash
curl https://YOUR_SITE/api/method/anoop_starter_app.api.ping.ping
```

Expected response:

```json
{"message": {"ok": true, "app": "anoop_starter_app"}}
```

## Frappe Cloud

1. Push this repository to GitHub.
2. In Frappe Cloud, use a Private Bench / Bench Group.
3. Add this GitHub repo as a custom app.
4. Deploy the bench.
5. Install the app on your site from the site's Apps page.

## Extend later

Typical next additions:

- DocTypes under `anoop_starter_app/anoop_starter_app/doctype/`
- Fixtures in `hooks.py`
- Scheduled jobs in `hooks.py`
- Custom APIs under `anoop_starter_app/api/`
- Desk assets under `anoop_starter_app/public/`
