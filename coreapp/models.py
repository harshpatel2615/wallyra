from django.db import models


class ContactMessage(models.Model):
    RESPONSE_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('responded', 'Responded'),
        ('closed', 'Closed'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    response_status = models.CharField(max_length=20, choices=RESPONSE_STATUS_CHOICES, default='pending')
    submitted_at = models.DateTimeField(auto_now_add=True)
    responded_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class AdvertisementSettings(models.Model):
    ad_enabled = models.BooleanField(default=False)
    adsense_publisher_id = models.CharField(max_length=50, blank=True)
    auto_ads_enabled = models.BooleanField(default=False)
    homepage_ad_slot_id = models.CharField(max_length=50, blank=True)
    gallery_ad_slot_id = models.CharField(max_length=50, blank=True)
    wallpaper_detail_ad_slot_id = models.CharField(max_length=50, blank=True)
    footer_ad_slot_id = models.CharField(max_length=50, blank=True)

    class Meta:
        verbose_name_plural = 'Advertisement Settings'

    def __str__(self):
        return 'Advertisement Settings'


class SiteSettings(models.Model):
    website_name = models.CharField(max_length=100, default='Wallyra')
    tagline = models.CharField(max_length=200, default='Captured by Nature. Created for Your Screen.')
    logo = models.FileField(upload_to='site/', blank=True, null=True)
    favicon = models.FileField(upload_to='site/', blank=True, null=True)
    contact_email = models.EmailField(blank=True)
    
    # Social media links
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    pinterest_url = models.URLField(blank=True)
    
    # Maintenance mode
    maintenance_mode = models.BooleanField(default=False)
    maintenance_message = models.TextField(blank=True)
    
    # Analytics
    google_analytics_id = models.CharField(max_length=50, blank=True)
    
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.website_name


class WebsiteVisit(models.Model):
    DEVICE_CHOICES = [
        ('desktop', 'Desktop'),
        ('mobile', 'Mobile'),
        ('tablet', 'Tablet'),
        ('other', 'Other'),
    ]

    session_id = models.CharField(max_length=100)
    page_url = models.CharField(max_length=500)
    page_title = models.CharField(max_length=200, blank=True)
    device_type = models.CharField(max_length=20, choices=DEVICE_CHOICES, blank=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    visited_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-visited_at']
        indexes = [
            models.Index(fields=['session_id']),
            models.Index(fields=['visited_at']),
        ]

    def __str__(self):
        return f"{self.page_url} - {self.visited_at}"
