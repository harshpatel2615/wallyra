from django.shortcuts import render
from django.db.models import Count, Sum
from wallpaperapp.models import Wallpaper, Download
from coreapp.models import WebsiteVisit
from datetime import datetime, timedelta
from django.utils import timezone


def analytics_dashboard(request):
    # Only allow admin users
    if not request.user.is_staff:
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Access denied. Admin only.")
    
    # Get current date and date 30 days ago
    today = timezone.now().date()
    thirty_days_ago = today - timedelta(days=30)
    
    # Overall statistics
    total_wallpapers = Wallpaper.objects.filter(is_published=True).count()
    total_categories = Wallpaper.objects.values('categories').distinct().count()
    total_downloads = Download.objects.count()
    total_views = Wallpaper.objects.aggregate(total=Sum('view_count'))['total'] or 0
    
    # Recent downloads
    recent_downloads = Download.objects.select_related('wallpaper').order_by('-downloaded_at')[:10]
    
    # Most viewed wallpapers
    most_viewed = Wallpaper.objects.filter(is_published=True).order_by('-view_count')[:10]
    
    # Most downloaded wallpapers
    most_downloaded_wallpapers = Wallpaper.objects.filter(is_published=True).order_by('-download_count')[:10]
    
    # Daily visitors (last 30 days)
    daily_visitors = []
    daily_labels = []
    for i in range(30):
        date = thirty_days_ago + timedelta(days=i)
        count = WebsiteVisit.objects.filter(visited_at__date=date).count()
        daily_visitors.append(count)
        daily_labels.append(date.strftime('%m/%d'))
    
    # Daily downloads (last 30 days)
    daily_downloads = []
    for i in range(30):
        date = thirty_days_ago + timedelta(days=i)
        count = Download.objects.filter(downloaded_at__date=date).count()
        daily_downloads.append(count)
    
    # Category distribution
    from wallpaperapp.models import Category
    category_stats = []
    for category in Category.objects.filter(is_active=True):
        count = Wallpaper.objects.filter(categories=category, is_published=True).count()
        if count > 0:
            category_stats.append({'name': category.name, 'count': count})
    
    context = {
        'total_wallpapers': total_wallpapers,
        'total_categories': total_categories,
        'total_downloads': total_downloads,
        'total_views': total_views,
        'recent_downloads': recent_downloads,
        'most_viewed': most_viewed,
        'most_downloaded_wallpapers': most_downloaded_wallpapers,
        'daily_visitors': daily_visitors,
        'daily_labels': daily_labels,
        'daily_downloads': daily_downloads,
        'category_stats': category_stats,
    }
    return render(request, 'analytics/analytics_dashboard.html', context)
