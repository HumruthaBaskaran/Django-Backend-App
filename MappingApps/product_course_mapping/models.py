from django.db import models
from MasterApps.product.models import Product
from MasterApps.course.models import Course
from django_intern_project.common.models import TimeStampModel


class ProductCourseMapping(TimeStampModel):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    primary_mapping = models.BooleanField(default=False)


    class Meta:
        unique_together = ("product", "course")