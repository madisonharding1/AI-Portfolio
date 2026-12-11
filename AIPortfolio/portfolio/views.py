import os
from django.shortcuts import render, get_object_or_404
from .models import Project

def site_settings(request):
    return {'chatbase_id': os.environ.get('CHATBASE_ID','')}

def index(request):
    return render(request,'portfolio/index.html',{'projects':Project.objects.all()})

def projects(request):
    return render(request,'portfolio/projects.html',{'projects':Project.objects.all()})

def project(request, slug):
    return render(request,'portfolio/project.html',{'project':get_object_or_404(Project,slug=slug)})

def about(request): return render(request,'portfolio/about.html')
def skills(request): return render(request,'portfolio/skills.html')
def resume(request): return render(request,'portfolio/resume.html')
def contact(request): return render(request,'portfolio/contact.html')
