from django import forms

from blogs.models import Blog, Category


class CategoryForms(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'category', 'short_description', 'blog_body', 'featured_image', 'status', 'is_featured')