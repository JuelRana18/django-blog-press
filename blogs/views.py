from django.shortcuts import get_object_or_404, render

from blogs.models import Blog

# Create your views here.
def posts_by_category(request, category_id):
    postsBc = Blog.objects.filter(status=Blog.Status.PUBLISHED, category=category_id)

    context = {'postsBc': postsBc,}

    return render(request, 'posts/posts_by_category.html', context)


def blogs(request, slug):
    blog = get_object_or_404(Blog, slug=slug, status=Blog.Status.PUBLISHED)
    
    # একই ক্যাটাগরির অন্য ৪টি পোস্ট আনা (বর্তমান পোস্টটি বাদ দিয়ে)
    related_posts = Blog.objects.filter(category=blog.category, status=Blog.Status.PUBLISHED).exclude(id=blog.id).order_by('-created_at')[:4]

    context = {
        'blog': blog,
        'related_posts': related_posts,
    }
    
    return render(request, 'posts/blog.html', context)