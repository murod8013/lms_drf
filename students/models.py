# students/models.py
from django.db import models
from django.conf import settings
from courses.models import Course

class Group(models.Model):
    name = models.CharField(max_length=255)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='groups')
    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='student_groups',
        limit_choices_to={'role': 'student'},
        blank=True
    )

    def __str__(self):
        return self.name