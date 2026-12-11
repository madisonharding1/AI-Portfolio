# Madison Harding | AI portfolio

## Windows CMD (run from extracted AIPortfolio folder)

```
py -m venv django_venv
django_venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/. The migrations create the five project records. Use `python manage.py createsuperuser` and `/admin/` to edit them. No public login required.

## Chatbase (required)
Create a new personal assistant in Chatbase. Train it using `chatbase_knowledge.txt` and only approved public information. Set its instructions to answer using supplied facts, acknowledge uncertainty and never reveal private data. Use the public chatbot ID from your Chatbase embed settings (not an API key). In CMD, before starting the server: `set CHATBASE_ID=YOUR_ID`. The shared base template embeds the widget on every page. If the embed instructions supplied by Chatbase differ, use the current official snippet in `portfolio/templates/portfolio/base.html`. Verify in browser. Configure allowed domains in Chatbase if needed.

## GitHub + Render
Create a new repository for this portfolio (not the existing Pickleball repository). Commit the files in this folder. Render web service: build command `pip install -r requirements.txt && python manage.py collectstatic --noinput`; start command `bash start.sh`. Set environment variables `SECRET_KEY` (generate a random value), `DEBUG=0`, `CHATBASE_ID` (public widget ID). Set `DATABASE_URL` to a persistent PostgreSQL connection if available; otherwise SQLite changes made after deployment may be lost on restart. Seed data is recreated from migrations for a new database. Do not commit secrets or databases. Verify all pages after deployment.

## TODO after initial launch
- Job Search: add sanitized final JSON export URL when Madison supplies it; add screenshot, results and verify whether LangChain or n8n was used. Edit database record and update seed migration for fresh deployments (or use a new data migration for existing deployments).
- Machine learning: add real code, confusion matrix and measured accuracy; current conceptual diagram is not an actual result.
- Courtline: add actual screenshots if available; links already present.
- Movie: confirm Google AI product and individual contributions.
- Review case study reflections and wording for accuracy before interview.
- Chatbase: add actual ID, verify training, test widget locally and on Render.
- Resume: phone number redacted in public PDF; verify contact details before publishing.
