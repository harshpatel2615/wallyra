from django.urls import path
from . import views

urlpatterns = [
    path('', views.wallpaper_list, name='wallpaper_list'),
    path('category/<slug:category_slug>/', views.wallpaper_by_category, name='wallpaper_by_category'),
    path('tag/<slug:tag_slug>/', views.wallpaper_by_tag, name='wallpaper_by_tag'),
    path('featured/', views.featured_wallpapers, name='featured_wallpapers'),
    path('trending/', views.trending_wallpapers, name='trending_wallpapers'),
    path('latest/', views.latest_wallpapers, name='latest_wallpapers'),
    path('most-downloaded/', views.most_downloaded, name='most_downloaded'),
    path('search/', views.search, name='search'),
    path('<slug:slug>/', views.wallpaper_detail, name='wallpaper_detail'),
    path('<slug:slug>/download/', views.download_wallpaper, name='download_wallpaper'),
    path('favourites/', views.favourites, name='favourites'),
]
