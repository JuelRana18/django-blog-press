from django.shortcuts import get_object_or_404, render
from django.db.models import Q
from blogs.models import Blog, Category

# Create your views here.
def posts_by_category(request, category_id):
    postsBc = Blog.objects.filter(status=Blog.Status.PUBLISHED, category=category_id)
    category = Category.objects.get(pk=category_id)

    context = {
        'postsBc': postsBc,
        'category': category,
        }

    return render(request, 'blogs/posts_by_category.html', context)


def blogs(request, slug):
    blog = get_object_or_404(Blog, slug=slug, status=Blog.Status.PUBLISHED)
    
    # একই ক্যাটাগরির অন্য ৪টি পোস্ট আনা (বর্তমান পোস্টটি বাদ দিয়ে)
    related_posts = Blog.objects.filter(category=blog.category, status=Blog.Status.PUBLISHED).exclude(id=blog.id).order_by('-created_at')[:4]

    context = {
        'blog': blog,
        'related_posts': related_posts,
    }
    
    return render(request, 'blogs/blog.html', context)


def search(request):
    keyword = request.GET.get('keyword')

    blogs = Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | 
                                Q(blog_body__icontains=keyword), status=Blog.Status.PUBLISHED)

    context = {
        'blogs': blogs,
        'keyword': keyword,
    }
    return render(request, 'blogs/search.html', context)