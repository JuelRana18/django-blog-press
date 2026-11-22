from django.contrib import admin
from .models import Category, Blog, About, social_media, Comment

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

admin.site.register(Category)
admin.site.register(Blog, BlogAdmin)

admin.site.register(About, AboutAdmin)
admin.site.register(social_media)
admin.site.register(Comment)
