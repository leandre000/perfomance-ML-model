from django.contrib import admin
from .models import StudentPerformance


@admin.register(StudentPerformance)
class StudentPerformanceAdmin(admin.ModelAdmin):
    """Admin interface for StudentPerformance model"""
    list_display = ('hours_studied', 'previous_scores', 'extracurricular', 
                    'sleep_hours', 'sample_papers', 'performance_index')
    list_filter = ('extracurricular',)
    search_fields = ('performance_index',)
