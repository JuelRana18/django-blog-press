from django.contrib import auth
from django.shortcuts import redirect, render

from blogs.models import Blog
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm



def home(request):
    featured_posts = Blog.objects.filter(is_featured=True, status=Blog.Status.PUBLISHED ).order_by('updated_at')[:3]
    posts = Blog.objects.filter(is_featured=False, status=Blog.Status.PUBLISHED).order_by('-created_at')[:9]
    editor_blogs = Blog.objects.filter(author__username='Editor1', status=Blog.Status.PUBLISHED).order_by('-created_at')[:2]
    manager_blogs = Blog.objects.filter(author__username='Manager2', status=Blog.Status.PUBLISHED).order_by('-created_at')[:2]
    breakin_news = Blog.objects.filter(is_breaking=True, status=Blog.Status.PUBLISHED).order_by('-created_at')[:3]
    most_read_posts = Blog.objects.filter(status=Blog.Status.PUBLISHED).order_by('view_count')[:5] 



    context = {
        'featured_posts':featured_posts,
        'posts' : posts,
        'editor_blogs': editor_blogs,
        'manager_blogs': manager_blogs,
        'breakin_news': breakin_news,
        'most_read_posts': most_read_posts,
    }
    return render(request, 'home.html', context)


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistrationForm()

    context = {
        'form': form,
    }
    return render(request, 'register.html', context)


def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = auth.authenticate(username=username, password=password)
            if user is not None :
                auth.login(request, user)
                return redirect('dashboards')
    else:
        form = AuthenticationForm()

    context = {
        'form': form,
    }
    return render(request, 'login.html', context)


def logout(request):
    auth.logout(request)
    return redirect('home')