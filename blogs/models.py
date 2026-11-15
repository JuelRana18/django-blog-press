from django.db import models
import math
from django.utils.html import strip_tags
from django.contrib.auth.models import User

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
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    @property
    def read_time(self):
        # HTML ট্যাগ থাকলে তা বাদ দিয়ে শুধু মূল লেখা নেওয়া হচ্ছে
        plain_text = strip_tags(self.blog_body)
        # মোট শব্দসংখ্যা গণনা
        word_count = len(plain_text.split())
        # প্রতি মিনিটে ২০০ শব্দ হিসেবে সময় বের করা (কমপক্ষে ১ মিনিট দেখাবে)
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


