from django.contrib import admin
from .models import ContactMessage, AdvertisementSettings, SiteSettings, WebsiteVisit


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'response_status', 'submitted_at']
    list_filter = ['response_status', 'submitted_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['submitted_at']


@admin.register(AdvertisementSettings)
class AdvertisementSettingsAdmin(admin.ModelAdmin):
    list_display = ['ad_enabled', 'adsense_publisher_id', 'auto_ads_enabled']
    fieldsets = (
        ('General', {
            'fields': ('ad_enabled', 'adsense_publisher_id', 'auto_ads_enabled')
        }),
        ('Ad Slots', {
            'fields': ('homepage_ad_slot_id', 'gallery_ad_slot_id', 'wallpaper_detail_ad_slot_id', 'footer_ad_slot_id')
        }),
    )


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['website_name', 'tagline', 'contact_email', 'maintenance_mode', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('website_name', 'tagline', 'logo', 'favicon', 'contact_email')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'youtube_url', 'pinterest_url')
        }),
        ('Maintenance Mode', {
            'fields': ('maintenance_mode', 'maintenance_message')
        }),
        ('Analytics', {
            'fields': ('google_analytics_id',)
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(WebsiteVisit)
class WebsiteVisitAdmin(admin.ModelAdmin):
    list_display = ['page_url', 'page_title', 'device_type', 'ip_address', 'visited_at']
    list_filter = ['device_type', 'visited_at']
    search_fields = ['page_url', 'page_title', 'session_id']
    readonly_fields = ['visited_at']
