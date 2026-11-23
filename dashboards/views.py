from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.admin.views.decorators import staff_member_required
from blogs.models import Blog, Category, Newsletter
from .forms import BlogPostForm,CategoryForms, UserAddForms, UserEditForm
from blogs.forms import NewsletterForm
from django.contrib.auth.models import User

# Create your views here.
@staff_member_required(login_url='login')
def dashboards(request):
    all_posts = Blog.objects.all().count()
    all_categries = Category.objects.all().count()
    subcribers_count = Newsletter.objects.all().count()

    context ={
        'all_posts' : all_posts,
        'all_categries': all_categries,
        'subcribers_count' : subcribers_count,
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


# Users
def users(request):
    users = User.objects.all()

    context = {
        'users' : users,
    }
    return render(request, 'dashboards/users/users.html', context)

def add_users(request):
    if request.method == 'POST':
        form = UserAddForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users')
    else:
        form = UserAddForms()

    context = {
        'form': form,
    }
    return render(request, 'dashboards/users/add_users.html', context)

def edit_users(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserEditForm( request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('users')
    else:
        form = UserEditForm(instance=user)

    context = {
        'user' : user,
        'form' : form,
    }
    return render(request, 'dashboards/users/edit_users.html', context)

def delete_users(request, pk):
    user = get_object_or_404(User, pk=pk) 
    user.delete()
    return redirect('users')


# newsletters
def newsletters(request):
    subcribers = Newsletter.objects.all().order_by('updated_at')
    
    context = {
        'subcribers' : subcribers,
    }
    return render(request, 'dashboards/newsletters/newsletters.html', context)

def add_subscriber(request):
    if request.method == 'POST':
        nlform = NewsletterForm(request.POST)
        if nlform.is_valid():
            nlform.save()
            return redirect('newsletters')
    else:
        nlform = NewsletterForm()
    context = {
        'nlform': nlform,
    }
    return render(request, 'dashboards/newsletters/add_subscriber.html', context)

def edit_subscriber(request, pk):
    subscriber = get_object_or_404(Newsletter, pk=pk)
    if request.method == 'POST':
        nlform = NewsletterForm(request.POST, instance=subscriber)
        if nlform.is_valid():
            nlform.save()
            return redirect('newsletters')
    else:
        nlform = NewsletterForm(instance=subscriber)
    context = {
        'nlform': nlform,
        'subscriber': subscriber,
        }
    return render(request, 'dashboards/newsletters/edit_subscriber.html', context)

def delete_subscriber(request, pk):
    subscriber = get_object_or_404(Newsletter, pk=pk)
    subscriber.delete()
    return redirect('newsletters')
