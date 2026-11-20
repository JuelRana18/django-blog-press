from django.shortcuts import get_object_or_404, redirect, render

from blogs.models import Blog, Category
from django.contrib.auth.decorators import login_required
from .forms import BlogPostForm,CategoryForms
from django.template.defaultfilters import slugify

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

# For Categories
def categories(request):
    return render(request, 'dashboards/categories/categories.html')


def add_category(request):
    if request.method == 'POST':
        form = CategoryForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        form = CategoryForms()

    context = {
        'form': form,
    }
    return render(request, 'dashboards/categories/add_category.html', context)


def edit_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForms(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        form = CategoryForms(instance=category)
    context = {
        'form' : form,
        'category' : category,
    }
    return render(request, 'dashboards/categories/edit_category.html', context)


def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories')


# For posts
def posts(request):
    posts = Blog.objects.all()

    context = {
        'posts' : posts,
    }
    return render(request, 'dashboards/posts/posts.html', context)

def add_post(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save() # Automatic make slug in model
            return redirect('posts')
    else:
        form = BlogPostForm()

    context = {
        'form': form,
    }
    return render(request, 'dashboards/posts/add_post.html', context)


def edit_post(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('posts')
    else:
        form = BlogPostForm(instance=post)
    context = {
        'form' : form,
        'post': post,
    }
    return render(request, 'dashboards/posts/edit_post.html', context)

def delete_post(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    post.delete()
    return redirect('posts')



