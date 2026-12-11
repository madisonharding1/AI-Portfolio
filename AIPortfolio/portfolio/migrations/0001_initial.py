from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Project', fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('title',models.CharField(max_length=150)),('slug',models.SlugField(unique=True)),('category',models.CharField(max_length=100)),('summary',models.CharField(max_length=300)),('description',models.TextField()),('tools_used',models.CharField(max_length=300)),('features',models.TextField()),('contribution',models.TextField()),('challenges',models.TextField()),('lessons_learned',models.TextField()),('image',models.CharField(max_length=200,blank=True)),('github',models.URLField(blank=True)),('demo',models.URLField(blank=True)),('order',models.PositiveIntegerField(default=0))],options={'ordering':['order']})]
