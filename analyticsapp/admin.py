from django.contrib import admin
from .models import DailyStatistics, MonthlyStatistics


@admin.register(DailyStatistics)
class DailyStatisticsAdmin(admin.ModelAdmin):
    list_display = ['date', 'unique_visitors', 'page_views', 'downloads']
    list_filter = ['date']
    readonly_fields = ['date']


@admin.register(MonthlyStatistics)
class MonthlyStatisticsAdmin(admin.ModelAdmin):
    list_display = ['year', 'month', 'unique_visitors', 'page_views', 'downloads']
    list_filter = ['year', 'month']
    readonly_fields = ['year', 'month']
