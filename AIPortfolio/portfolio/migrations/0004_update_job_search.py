from django.db import migrations


def update_job_search(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(slug="job-search").update(
        summary='A Python-based multi-agent LangChain system that searches for job opportunities and automatically organizes results in Google Sheets.',
        description='Searching job boards and manually recording listings takes time. This project automates discovery and structured tracking from a natural-language request.',
        tools_used='Python · LangChain · OpenAI (GPT-4o-mini) · Adzuna API · Google Sheets API · OAuth 2.0',
        features='Two specialized LangChain agents: a search agent extracts job terms and location and calls Adzuna, then a Sheets agent saves the results. The system records job IDs, titles, companies, locations, salary ranges, links, posting dates and descriptions; matching IDs are updated to avoid inserting duplicates.',
        contribution='Implemented and tested the course job-search project in Python, connected the Adzuna and Google Sheets APIs, configured Google OAuth, and verified a successful search that saved 11 job listings.',
        challenges='Configuring Google OAuth test-user access and verifying that results were written to the correct Jobs worksheet.',
        lessons_learned='Specialized agents and deterministic tools can automate a business workflow; authentication, structured data and duplicate handling are essential to reliable results.',
        image='portfolio/images/job_search_terminal.webp',
        demo='https://docs.google.com/spreadsheets/d/140skE9ZAvSjOAr8qn2jGLesdOG8S0jQKIm82pfPWPxQ/edit?usp=sharing',
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0003_courtline_image")]
    operations = [migrations.RunPython(update_job_search, migrations.RunPython.noop)]
