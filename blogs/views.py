from django.shortcuts import render

from blogs.models import Blog

# Create your views here.
def posts_by_category(request, category_id):
    postsBc = Blog.objects.filter(status=Blog.Status.PUBLISHED, category=category_id)

    context = {'postsBc': postsBc,}
    
    return render(request, 'posts/posts_by_category.html', context)