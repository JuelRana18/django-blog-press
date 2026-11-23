from django.contrib import admin
from .models import Category, Blog, About, social_media, Comment, Newsletter

# Register your models here.
class BlogAdmin(admin.ModelAdmin):
    
    list_display = ('title', 'category', 'author', 'status', 'is_featured', 'created_at')
    list_editable = ('is_featured',)
    search_fields = ('id', 'title', 'category__category_name', 'status')
    readonly_fields = ('slug',)

class AboutAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        count = About.objects.all().count()
        if count == 0:
            return True
        return False


class NewsletterAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'subscribed_at')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)

admin.site.register(Category)
admin.site.register(Blog, BlogAdmin)

admin.site.register(About, AboutAdmin)
admin.site.register(social_media)
admin.site.register(Comment)
admin.site.register(Newsletter, NewsletterAdmin)
