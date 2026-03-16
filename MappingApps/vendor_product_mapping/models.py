from django.db import models
from MasterApps.vendor.models import Vendor
from MasterApps.product.models import Product
from django_intern_project.common.models import TimeStampModel


class VendorProductMapping(TimeStampModel):

    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ("vendor", "product")