from django.db import models
import math
from django.utils.html import strip_tags
from django.contrib.auth.models import User
from django.utils.text import slugify
import uuid

# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.category_name


# STATUS_CHOICES = (
#     ('draft', 'Draft'),
#     ('published', 'Published'),
# )

class Blog(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'
    title = models.CharField(max_length=150,)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    short_description = models.TextField(max_length=500)
    blog_body = models.TextField(max_length=5000)
    featured_image = models.ImageField(upload_to='uploads/%Y/%m/%d')
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.DRAFT)
    is_featured = models.BooleanField(default=False)
    is_breaking = models.BooleanField(default=False)
    likes = models.ManyToManyField(User, related_name='blog_likes', blank=True)
    like_count = models.PositiveIntegerField(default=0)
    view_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def total_likes(self):
        return self.likes.count()


    def save(self, *args, **kwargs):
        is_new = self.pk is None
        if  not self.slug:
            # at first make a temporary unique slug and save after saving it make post.id
            super().save(*args, **kwargs)
            self.slug = f"{slugify(self.title, allow_unicode=True)}-{self.pk}"
            kwargs['force_insert'] = False # second does not give the error
        super().save(*args, **kwargs)


    @property
    def read_time(self):
        plain_text = strip_tags(self.blog_body)
        
        word_count = len(plain_text.split())
        
        minutes = math.ceil(word_count / 200)
        return max(1, minutes)


    def __str__(self):
        return self.title


class About(models.Model):
    about_heading = models.CharField(max_length=30)
    about_body = models.TextField(max_length=300)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'About'

    def __str__(self):
        return self.about_heading


class social_media(models.Model):
    platform_name = models.CharField(max_length=100)
    platform_link = models.URLField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Social Media'

    def __str__(self):
        return self.platform_name


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments')
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    comment = models.TextField(max_length=500)
    is_approved = models.BooleanField(default=True) # if  True it does not make problem.when i don't use it.
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.comment


from django.db import models

class Newsletter(models.Model):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "News letter"
        verbose_name_plural = "News letters"
        ordering = ['-subscribed_at']



