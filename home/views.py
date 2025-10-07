from django.shortcuts import render
from .models import Resume, Project, Post
from django.views.generic import ListView

def home_view(request):
    resumes = Resume.objects.all().order_by('-date')
    projects = Project.objects.filter(
        category__in=['web_design', 'graphic']
    ).order_by('-start_date')
    
    return render(request, 'index.html', {
        'resumes': resumes,
        'projects': projects  # تغییر نام portfolios به projects
    })

class HomeView(ListView):
    model = Post
    template_name= 'index.html'

def blog_view(request):
        return render(request, 'blog.html')