from django.shortcuts import render

from blogs.models import Blog, Category
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='login')
def dashboards(request):
    all_posts = Blog.objects.all().count()
    all_categries = Category.objects.all().count()

    context ={
        'all_posts' : all_posts,
        'all_categries': all_categries,
    }
    return render(request, 'dashboards/dashboard.html', context)


def categories(request):
    return render(request, 'dashboards/categories.html')


def add_category(request):
    return render(request, 'dashboards/add_category.html')
