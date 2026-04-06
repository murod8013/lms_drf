# exams/models.py
from django.db import models
from courses.models import Course


class Exam(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams')
    title = models.CharField(max_length=255)
    date = models.DateTimeField()

    def __str__(self):
        return self.title