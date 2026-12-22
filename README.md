# MovieSpace

## Run the project (PowerShell)

Run these commands from the folder containing manage.py:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed_movies
    python manage.py runserver

Open http://127.0.0.1:8000/ in your browser.

## Update requirements.txt

After activating .venv and installing a package, run:

    python -m pip freeze > requirements.txt

## Deploy on Railway

1. Commit this project and push it to GitHub.
2. Create a Railway project from the GitHub repository and add a PostgreSQL service.
3. In the Django service, add variable references to the PostgreSQL service (replace Postgres if Railway gave the database a different service name):
   - PGHOST=${{Postgres.PGHOST}}
   - PGPORT=${{Postgres.PGPORT}}
   - PGDATABASE=${{Postgres.PGDATABASE}}
   - PGUSER=${{Postgres.PGUSER}}
   - PGPASSWORD=${{Postgres.PGPASSWORD}}
4. Set DEBUG=False and a unique SECRET_KEY in Railway Variables. Do not commit the production key. Railway's RAILWAY_PUBLIC_DOMAIN is added to allowed hosts and CSRF trusted origins automatically.
5. Deploy. The Procfile runs migrations, collects static files, and starts Gunicorn.
6. Once deployed, run python manage.py seed_movies once in the Railway service shell to populate the empty server database with the included sample catalogue.
7. Generate a public domain in the service Networking settings and verify the homepage, login, admin, CSS, and images.

WhiteNoise serves static assets. User uploaded images under media/ use the app filesystem by default and may be lost on redeploy; use persistent or object storage for long term retention.

The base template includes Open Graph sharing tags and a favicon. The social card is at static/images/moviespace-card.svg; if a sharing platform requires PNG/JPG, convert that artwork and update the og:image reference in templates/base.html.

Railpack reads runtime.txt to pin the Python version to 3.13.2. Procfile and railway.json define the same Django start command. Railway documents its legacy railway.json configuration as deprecated for new services, so if Railway ignores it, set the command in service settings.
