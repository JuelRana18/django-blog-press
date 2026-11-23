from .models import Category, About, social_media
from .forms import NewsletterForm

def get_categories(request):
    categories = Category.objects.all()
    return dict(categories=categories)


def get_about(request):
    about = About.objects.get()
    return dict(about=about)


def get_social_links(request):
    social_links = social_media.objects.all()
    return dict(social_links=social_links)



def newsletter_context(request):
    nlform = NewsletterForm()
    return dict(nlform=nlform)