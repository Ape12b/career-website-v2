# Careers website v2 — Flask tutorial extension

A small learning project following the Jovian careers website tutorial. The site renders a static collection of **sample** positions using Jinja templates, and exposes them as JSON for API practice. This is not an actual recruitment site; there is no application form, database, or accepting of personal information.

## Local run

Python 3.11 matches the historic Azure workflow.

```sh
python -m venv .venv
# Activate .venv for your shell first.
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open http://127.0.0.1:5000. The banner and people picture are served from this repository's static folder. Example API routes:

- `GET /api/jobs`: all sample entries.
- `GET /api/jobs?location=remote`: case-insensitive partial location filter.
- `GET /api/jobs/1`: a single sample entry; an unknown ID returns JSON and HTTP 404.

Run the Flask test-client checks (no live server or external service needed):

```sh
python -m unittest discover -s tests -v
```

The historical Azure workflow deploys on a push to main. Deployment credentials, subscription status and image rights must be confirmed before any new public deployment; these tests are local only.
