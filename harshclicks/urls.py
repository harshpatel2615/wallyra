"""
URL configuration for harshclicks project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from wallpaperapp.sitemaps import WallpaperSitemap, CategorySitemap, TagSitemap, StaticViewSitemap as WallpaperStaticSitemap
from blogapp.sitemaps import BlogPostSitemap, StaticViewSitemap as BlogStaticSitemap

sitemaps = {
    'wallpapers': WallpaperSitemap,
    'categories': CategorySitemap,
    'tags': TagSitemap,
    'wallpaper-static': WallpaperStaticSitemap,
    'blog': BlogPostSitemap,
    'blog-static': BlogStaticSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('coreapp.urls')),
    path('wallpapers/', include('wallpaperapp.urls')),
    path('accounts/', include('accountsapp.urls')),
    path('analytics/', include('analyticsapp.urls')),
    path('blog/', include('blogapp.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
]

# Serve static and media files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
