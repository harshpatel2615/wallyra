from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Wallpaper, Category, Tag


class WallpaperSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Wallpaper.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated_at


class CategorySitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.6

    def items(self):
        return Category.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.created_at


class TagSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.5

    def items(self):
        return Tag.objects.all()

    def lastmod(self, obj):
        return None


class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'daily'

    def items(self):
        return ['home', 'wallpaper_list', 'featured_wallpapers', 'latest_wallpapers', 'most_downloaded', 'blog_list', 'about', 'contact', 'faq']

    def location(self, item):
        return reverse(item)
