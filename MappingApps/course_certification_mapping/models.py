from django.db import models
from MasterApps.course.models import Course
from MasterApps.certification.models import Certification
from django_intern_project.common.models import TimeStampModel


class CourseCertificationMapping(TimeStampModel):

    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    certification = models.ForeignKey(Certification, on_delete=models.CASCADE)

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ("course", "certification")