from django.core.management.base import BaseCommand
from MappingApps.course_certification_mapping.models import CourseCertificationMapping
from MappingApps.product_course_mapping.models import ProductCourseMapping
from MappingApps.vendor_product_mapping.models import VendorProductMapping
from MasterApps.vendor.models import Vendor
from MasterApps.product.models import Product
from MasterApps.course.models import Course
from MasterApps.certification.models import Certification


class Command(BaseCommand):

    help = "Seed database with sample data"

    def handle(self, *args, **kwargs):

        # Vendors
        vendor1 = Vendor.objects.create(
            name="AWS",
            code="AWS",
            description="Amazon Cloud Vendor"
        )

        vendor2 = Vendor.objects.create(
            name="Microsoft",
            code="MSFT",
            description="Microsoft Vendor"
        )

        # Products
        product1 = Product.objects.create(
            name="EC2",
            code="EC2",
            description="Elastic Compute"
        )

        product2 = Product.objects.create(
            name="Azure VM",
            code="AZVM",
            description="Azure Virtual Machine"
        )

        # Courses
        course1 = Course.objects.create(
            name="AWS Cloud Practitioner",
            code="AWS-CP",
            description="Intro AWS course"
        )

        course2 = Course.objects.create(
            name="Azure Fundamentals",
            code="AZ-900",
            description="Intro Azure course"
        )

        # Certifications
        certification1 = Certification.objects.create(
            name="AWS Certification",
            code="AWS-CERT",
            description="AWS official certification"
        )

        certification2 = Certification.objects.create(
            name="Azure Certification",
            code="AZ-CERT",
            description="Azure official certification"
        )
        # Mappings
        vp1 = VendorProductMapping.objects.create(
            vendor=vendor1,
            product=product1,
            primary_mapping=True
        )
        vp2 = VendorProductMapping.objects.create(
            vendor=vendor1,
            product=product2,
            primary_mapping=False
        )
        vp3 = VendorProductMapping.objects.create(
            vendor=vendor2,
            product=product2,
            primary_mapping=True
        )

        pc1 = ProductCourseMapping.objects.create(
            product=product1,
            course=course1,
            primary_mapping=True
        )
        pc2 = ProductCourseMapping.objects.create(
            product=product1,
            course=course2,
            primary_mapping=False
        )
        pc3 = ProductCourseMapping.objects.create(
            product=product2,
            course=course2,
            primary_mapping=True
        )

        cc1 = CourseCertificationMapping.objects.create(
            course=course1,
            certification=certification1,
            primary_mapping=True
        )
        cc2 = CourseCertificationMapping.objects.create(
            course=course2,
            certification=certification2,
            primary_mapping=True
        )
        cc3 = CourseCertificationMapping.objects.create(
            course=course2,
            certification=certification1,
            primary_mapping=False
        )

        self.stdout.write(self.style.SUCCESS("Seed data inserted successfully"))