from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseForbidden
from .models import Wallpaper, Category, Tag


def wallpaper_list(request):
    wallpapers = Wallpaper.objects.filter(is_published=True)
    
    # Filter by orientation
    orientation = request.GET.get('orientation')
    if orientation:
        wallpapers = wallpapers.filter(orientation=orientation)
    
    # Filter by resolution
    min_resolution = request.GET.get('min_resolution')
    if min_resolution:
        width, height = map(int, min_resolution.split('x'))
        wallpapers = wallpapers.filter(width__gte=width, height__gte=height)
    
    # Sort
    sort = request.GET.get('sort', 'latest')
    if sort == 'latest':
        wallpapers = wallpapers.order_by('-created_at')
    elif sort == 'popular':
        wallpapers = wallpapers.order_by('-view_count')
    elif sort == 'downloaded':
        wallpapers = wallpapers.order_by('-download_count')
    
    # Pagination
    paginator = Paginator(wallpapers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'wallpapers': page_obj,
        'categories': Category.objects.filter(is_active=True),
        'current_sort': sort,
        'current_orientation': orientation,
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def wallpaper_by_category(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug, is_active=True)
    wallpapers = Wallpaper.objects.filter(categories=category, is_published=True)
    
    # Filter by orientation
    orientation = request.GET.get('orientation')
    if orientation:
        wallpapers = wallpapers.filter(orientation=orientation)
    
    # Sort
    sort = request.GET.get('sort', 'latest')
    if sort == 'latest':
        wallpapers = wallpapers.order_by('-created_at')
    elif sort == 'popular':
        wallpapers = wallpapers.order_by('-view_count')
    elif sort == 'downloaded':
        wallpapers = wallpapers.order_by('-download_count')
    
    # Pagination
    paginator = Paginator(wallpapers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'wallpapers': page_obj,
        'category': category,
        'categories': Category.objects.filter(is_active=True),
        'current_sort': sort,
        'current_orientation': orientation,
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def wallpaper_by_tag(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    wallpapers = Wallpaper.objects.filter(tags=tag, is_published=True)
    
    # Filter by orientation
    orientation = request.GET.get('orientation')
    if orientation:
        wallpapers = wallpapers.filter(orientation=orientation)
    
    # Sort
    sort = request.GET.get('sort', 'latest')
    if sort == 'latest':
        wallpapers = wallpapers.order_by('-created_at')
    elif sort == 'popular':
        wallpapers = wallpapers.order_by('-view_count')
    elif sort == 'downloaded':
        wallpapers = wallpapers.order_by('-download_count')
    
    # Pagination
    paginator = Paginator(wallpapers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'wallpapers': page_obj,
        'tag': tag,
        'categories': Category.objects.filter(is_active=True),
        'current_sort': sort,
        'current_orientation': orientation,
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def featured_wallpapers(request):
    wallpapers = Wallpaper.objects.filter(is_featured=True, is_published=True)
    
    context = {
        'wallpapers': wallpapers,
        'categories': Category.objects.filter(is_active=True),
        'page_title': 'Featured Wallpapers',
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def trending_wallpapers(request):
    wallpapers = Wallpaper.objects.filter(is_published=True).order_by('-view_count')[:20]
    
    context = {
        'wallpapers': wallpapers,
        'categories': Category.objects.filter(is_active=True),
        'page_title': 'Trending Wallpapers',
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def latest_wallpapers(request):
    wallpapers = Wallpaper.objects.filter(is_published=True).order_by('-created_at')[:20]
    
    context = {
        'wallpapers': wallpapers,
        'categories': Category.objects.filter(is_active=True),
        'page_title': 'Latest Wallpapers',
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def most_downloaded(request):
    wallpapers = Wallpaper.objects.filter(is_published=True).order_by('-download_count')[:20]
    
    context = {
        'wallpapers': wallpapers,
        'categories': Category.objects.filter(is_active=True),
        'page_title': 'Most Downloaded',
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def search(request):
    query = request.GET.get('q', '')
    wallpapers = Wallpaper.objects.filter(is_published=True)
    
    if query:
        wallpapers = wallpapers.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(tags__name__icontains=query) |
            Q(categories__name__icontains=query)
        ).distinct()
    
    context = {
        'wallpapers': wallpapers,
        'query': query,
        'categories': Category.objects.filter(is_active=True),
        'page_title': f'Search Results for "{query}"' if query else 'Search',
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def wallpaper_detail(request, slug):
    wallpaper = get_object_or_404(Wallpaper, slug=slug, is_published=True)
    
    # Increment view count
    wallpaper.view_count += 1
    wallpaper.save()
    
    # Get related wallpapers
    related_wallpapers = Wallpaper.objects.filter(
        categories__in=wallpaper.categories.all(),
        is_published=True
    ).exclude(id=wallpaper.id).distinct()[:6]
    
    context = {
        'wallpaper': wallpaper,
        'related_wallpapers': related_wallpapers,
        'categories': Category.objects.filter(is_active=True),
    }
    return render(request, 'wallpapers/wallpaper_detail.html', context)


@csrf_exempt
def download_wallpaper(request, slug):
    wallpaper = get_object_or_404(Wallpaper, slug=slug, is_published=True)
    
    # Increment download count
    wallpaper.download_count += 1
    wallpaper.save()
    
    # Create download record
    from .models import Download
    Download.objects.create(
        wallpaper=wallpaper,
        user=request.user if request.user.is_authenticated else None,
        session_id=request.session.session_key,
        ip_address=get_client_ip(request)
    )
    
    # Serve the file
    from django.http import FileResponse
    import os
    file_path = wallpaper.original_image.path
    if os.path.exists(file_path):
        response = FileResponse(open(file_path, 'rb'))
        response['Content-Disposition'] = f'attachment; filename="{wallpaper.slug}.{wallpaper.file_format.lower()}"'
        return response
    else:
        from django.http import HttpResponseNotFound
        return HttpResponseNotFound('File not found')


def favourites(request):
    # For now, return empty list - will implement with user authentication later
    context = {
        'wallpapers': [],
        'categories': Category.objects.filter(is_active=True),
        'page_title': 'My Favourites',
    }
    return render(request, 'wallpapers/wallpaper_list.html', context)


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip
