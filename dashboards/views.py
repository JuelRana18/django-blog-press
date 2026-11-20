from django.shortcuts import get_object_or_404, redirect, render

from blogs.models import Blog, Category
from django.contrib.auth.decorators import login_required

from .forms import CategoryForms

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
    return render(request, 'dashboards/add_category.html', context)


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
    return render(request, 'dashboards/edit_category.html', context)


def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories')
