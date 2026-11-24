from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponseRedirect
from django.db.models import Q
from .models import Blog, Category, Comment, Newsletter
from django.contrib import messages






# Create your views here.
def posts_by_category(request, category_id):
    postsBc = Blog.objects.filter(status=Blog.Status.PUBLISHED, category=category_id)
    category = Category.objects.get(pk=category_id)

    context = {
        'postsBc': postsBc,
        'category': category,
        }

    return render(request, 'blogs/posts_by_category.html', context)


def single_blogs(request, slug):
    single_blog = get_object_or_404(Blog, slug=slug, status=Blog.Status.PUBLISHED)
    related_posts = Blog.objects.filter(category=single_blog.category, status=Blog.Status.PUBLISHED).exclude(id=single_blog.id).order_by('-created_at')[:4]

    if request.method == 'POST':
        comment = Comment()
        comment.user = request.user
        comment.blog = single_blog
        comment.comment = request.POST['comment']
        comment.save()
        return HttpResponseRedirect(request.path_info)

    # comments
    comments = Comment.objects.filter(blog=single_blog)
    comment_count = comments.count()

    # like
    # Check if this visitor has already liked the post.
    liked_blogs = request.session.get('liked_blogs', [])
    is_liked = single_blog.pk in liked_blogs

    context = {
        'single_blog': single_blog,
        'related_posts': related_posts,
        'comments' : comments,
        'comment_count': comment_count,
        'is_liked' : is_liked,
    }
    
    return render(request, 'blogs/single_blogs.html', context)


def search(request):
    keyword = request.GET.get('keyword')

    blogs = Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | 
                                Q(blog_body__icontains=keyword), status=Blog.Status.PUBLISHED)

    context = {
        'blogs': blogs,
        'keyword': keyword,
    }
    return render(request, 'blogs/search.html', context)




def like_blog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)

    # Get a list of posts liked by the user from the session.
    liked_blogs = request.session.get('liked_blogs', [])
    if pk in liked_blogs:
        # If it was already liked, it will be unliked.
        if blog.like_count > 0:
            blog.like_count -= 1
        else:
            liked_blogs.remove(pk)
    else:
        # New line added here
        blog.like_count += 1
        liked_blogs.append(pk)
    blog.save()
    request.session['liked_blogs'] = liked_blogs # Upadate the session.

    return redirect('single_blogs', slug=blog.slug)


def newsletter_subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            newsletter, created = Newsletter.objects.get_or_create(email=email)
            if created:
                messages.success( request,'Successfully subscribed!')
            elif not newsletter.is_active:
                newsletter.is_active = True
                newsletter.save()
                messages.success(request,'Subscription activated!')
            else:
                messages.warning( request,'Already subscribed!')
        else:
            messages.error(request, 'Please enter your email.')

    return redirect(request.META.get('HTTP_REFERER', '/'))
