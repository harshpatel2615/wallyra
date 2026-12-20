from django.shortcuts import render
from wallpaperapp.models import Wallpaper, Category
from blogapp.models import BlogPost


def home(request):
    featured_wallpapers = Wallpaper.objects.filter(is_featured=True, is_published=True)[:6]
    latest_wallpapers = Wallpaper.objects.filter(is_published=True).order_by('-created_at')[:6]
    categories = Category.objects.filter(is_active=True)[:8]
    blog_posts = BlogPost.objects.filter(status='published').order_by('-published_at')[:3]
    
    # Get counts
    total_wallpapers = Wallpaper.objects.filter(is_published=True).count()
    total_categories = Category.objects.filter(is_active=True).count()
    total_downloads = sum(w.download_count for w in Wallpaper.objects.all())
    
    context = {
        'featured_wallpapers': featured_wallpapers,
        'latest_wallpapers': latest_wallpapers,
        'categories': categories,
        'blog_posts': blog_posts,
        'total_wallpapers': total_wallpapers,
        'total_categories': total_categories,
        'total_downloads': total_downloads,
    }
    return render(request, 'core/home.html', context)


def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')

def privacy(request):
    return render(request, 'core/privacy.html')

def terms(request):
    return render(request, 'core/terms.html')

def cookie_policy(request):
    return render(request, 'core/cookie_policy.html')

def faq(request):
    return render(request, 'core/faq.html')

def copyright(request):
    return render(request, 'core/copyright.html')

def report(request):
    return render(request, 'core/report.html')
