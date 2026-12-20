from django.contrib import admin
from .models import Category, Tag, Wallpaper, Download, Favourite


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Wallpaper)
class WallpaperAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'photographer_name', 'resolution', 'orientation', 'view_count', 'download_count', 'is_featured', 'is_published', 'created_at']
    list_filter = ['is_published', 'is_featured', 'orientation', 'license_type', 'categories', 'created_at']
    search_fields = ['title', 'description', 'photographer_name', 'photography_location']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['categories', 'tags']
    readonly_fields = ['view_count', 'download_count', 'created_at', 'updated_at', 'file_size', 'file_format']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'photographer_name')
        }),
        ('Images', {
            'fields': ('original_image', 'preview_image', 'thumbnail_image')
        }),
        ('Categories and Tags', {
            'fields': ('categories', 'tags')
        }),
        ('Image Metadata', {
            'fields': ('width', 'height', 'resolution', 'aspect_ratio', 'orientation', 'file_size', 'file_format')
        }),
        ('Photography Details', {
            'fields': ('photography_location', 'camera_details', 'photography_date')
        }),
        ('Statistics', {
            'fields': ('view_count', 'download_count')
        }),
        ('Status', {
            'fields': ('is_featured', 'is_published')
        }),
        ('Copyright and License', {
            'fields': ('copyright_info', 'license_type')
        }),
        ('SEO', {
            'fields': ('seo_title', 'meta_description')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ['wallpaper', 'user', 'session_id', 'downloaded_at', 'ip_address']
    list_filter = ['downloaded_at']
    search_fields = ['wallpaper__title', 'user__username', 'session_id']
    readonly_fields = ['downloaded_at']


@admin.register(Favourite)
class FavouriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'wallpaper', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'wallpaper__title']
    readonly_fields = ['created_at']
