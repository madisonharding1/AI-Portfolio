from django.db import migrations


def add_courtline_image(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')
    Project.objects.filter(slug='pickleball').update(
        image='portfolio/images/courtline.webp'
    )


class Migration(migrations.Migration):
    dependencies = [('portfolio', '0002_projects')]
    operations = [migrations.RunPython(add_courtline_image, migrations.RunPython.noop)]
