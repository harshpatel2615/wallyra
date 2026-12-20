from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model
import os

User = get_user_model()


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    category_image = models.FileField(upload_to='categories/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('wallpaper_by_category', kwargs={'category_slug': self.slug})


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('wallpaper_by_tag', kwargs={'tag_slug': self.slug})


class Wallpaper(models.Model):
    ORIENTATION_CHOICES = [
        ('portrait', 'Portrait'),
        ('landscape', 'Landscape'),
        ('square', 'Square'),
    ]

    LICENSE_CHOICES = [
        ('free', 'Free for Personal Use'),
        ('cc0', 'CC0 (Public Domain)'),
        ('cc-by', 'CC BY (Attribution)'),
        ('commercial', 'Commercial License'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    
    # Image fields
    original_image = models.FileField(upload_to='wallpapers/')
    preview_image = models.FileField(upload_to='previews/', blank=True, null=True)
    thumbnail_image = models.FileField(upload_to='thumbnails/', blank=True, null=True)
    
    # Photographer info
    photographer_name = models.CharField(max_length=100, default='HarshClicks')
    
    # Categories and tags
    categories = models.ManyToManyField(Category, related_name='wallpapers', blank=True)
    tags = models.ManyToManyField(Tag, related_name='wallpapers', blank=True)
    
    # Image metadata
    width = models.PositiveIntegerField(blank=True, null=True)
    height = models.PositiveIntegerField(blank=True, null=True)
    resolution = models.CharField(max_length=20, blank=True, help_text='e.g., 1920x1080')
    aspect_ratio = models.CharField(max_length=10, blank=True, help_text='e.g., 16:9')
    orientation = models.CharField(max_length=20, choices=ORIENTATION_CHOICES, blank=True)
    file_size = models.PositiveIntegerField(blank=True, null=True, help_text='Size in bytes')
    file_format = models.CharField(max_length=10, blank=True, help_text='e.g., JPG, PNG')
    
    # Photography details
    photography_location = models.CharField(max_length=200, blank=True)
    camera_details = models.CharField(max_length=200, blank=True)
    photography_date = models.DateField(blank=True, null=True)
    
    # Statistics
    view_count = models.PositiveIntegerField(default=0)
    download_count = models.PositiveIntegerField(default=0)
    
    # Status
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    # Copyright and license
    copyright_info = models.CharField(max_length=200, blank=True)
    license_type = models.CharField(max_length=20, choices=LICENSE_CHOICES, default='free')
    
    # SEO
    seo_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['is_published']),
            models.Index(fields=['is_featured']),
            models.Index(fields=['created_at']),
            models.Index(fields=['view_count']),
            models.Index(fields=['download_count']),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('wallpaper_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        # Auto-generate resolution from width and height
        if self.width and self.height:
            self.resolution = f"{self.width}x{self.height}"
            # Calculate aspect ratio
            from math import gcd
            divisor = gcd(self.width, self.height)
            self.aspect_ratio = f"{self.width//divisor}:{self.height//divisor}"
            # Determine orientation
            if self.width > self.height:
                self.orientation = 'landscape'
            elif self.height > self.width:
                self.orientation = 'portrait'
            else:
                self.orientation = 'square'
        
        # Get file size
        if self.original_image:
            self.file_size = self.original_image.size
            self.file_format = os.path.splitext(self.original_image.name)[1].upper().replace('.', '')
        
        super().save(*args, **kwargs)


class Download(models.Model):
    wallpaper = models.ForeignKey(Wallpaper, on_delete=models.CASCADE, related_name='downloads')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='downloads')
    session_id = models.CharField(max_length=100, blank=True)
    downloaded_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)

    class Meta:
        ordering = ['-downloaded_at']
        indexes = [
            models.Index(fields=['wallpaper']),
            models.Index(fields=['downloaded_at']),
        ]

    def __str__(self):
        return f"{self.wallpaper.title} - {self.downloaded_at}"


class Favourite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favourites')
    wallpaper = models.ForeignKey(Wallpaper, on_delete=models.CASCADE, related_name='favourites')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'wallpaper']
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.wallpaper.title}"
