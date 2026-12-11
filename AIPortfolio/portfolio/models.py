from django.db import models
class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=100)
    summary = models.CharField(max_length=300)
    description = models.TextField()
    tools_used = models.CharField(max_length=300)
    features = models.TextField()
    contribution = models.TextField()
    challenges = models.TextField()
    lessons_learned = models.TextField()
    image = models.CharField(max_length=200, blank=True)
    github = models.URLField(blank=True)
    demo = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ['order']
    def __str__(self):
        return self.title
