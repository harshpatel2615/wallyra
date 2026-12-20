from django.db import models


class DailyStatistics(models.Model):
    date = models.DateField(unique=True)
    unique_visitors = models.PositiveIntegerField(default=0)
    page_views = models.PositiveIntegerField(default=0)
    downloads = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-date']
        indexes = [
            models.Index(fields=['date']),
        ]

    def __str__(self):
        return f"Stats for {self.date}"


class MonthlyStatistics(models.Model):
    year = models.PositiveIntegerField()
    month = models.PositiveIntegerField()
    unique_visitors = models.PositiveIntegerField(default=0)
    page_views = models.PositiveIntegerField(default=0)
    downloads = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ['year', 'month']
        ordering = ['-year', '-month']
        indexes = [
            models.Index(fields=['year', 'month']),
        ]

    def __str__(self):
        return f"Stats for {self.year}-{self.month:02d}"
