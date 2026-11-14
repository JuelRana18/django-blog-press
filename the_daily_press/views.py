from django.shortcuts import render

from blogs.models import Blog



def home(request):
    featured_posts = Blog.objects.filter(is_featured=True, status=Blog.Status.PUBLISHED )
    posts = Blog.objects.filter(is_featured=False, status=Blog.Status.PUBLISHED)


    context = {
        'featured_posts':featured_posts,
        'posts' : posts,
    }
    return render(request, 'home.html', context)