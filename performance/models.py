from django.db import models


class StudentPerformance(models.Model):
    """Model to store student performance data"""
    hours_studied = models.IntegerField()
    previous_scores = models.IntegerField()
    extracurricular = models.BooleanField()
    sleep_hours = models.IntegerField()
    sample_papers = models.IntegerField()
    performance_index = models.FloatField()

    def __str__(self):
        return f"Performance: {self.performance_index}"

    class Meta:
        verbose_name = "Student Performance"
        verbose_name_plural = "Student Performances"
