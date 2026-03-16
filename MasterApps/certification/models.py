from django.db import models

from django_intern_project.common.models import TimeStampModel

class Certification(TimeStampModel):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name