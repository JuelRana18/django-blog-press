from django.shortcuts import redirect, render

from blogs.models import Blog
from .forms import RegistrationForm



def home(request):
    featured_posts = Blog.objects.filter(is_featured=True, status=Blog.Status.PUBLISHED )
    posts = Blog.objects.filter(is_featured=False, status=Blog.Status.PUBLISHED)


    context = {
        'featured_posts':featured_posts,
        'posts' : posts,
    }
    return render(request, 'home.html', context)


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegistrationForm()

    context = {
        'form': form,
    }
    return render(request, 'blogs/register.html', context)