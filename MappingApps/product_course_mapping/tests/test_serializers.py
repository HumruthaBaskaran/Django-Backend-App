from django.test import TestCase

from MasterApps.product.models import Product
from MasterApps.course.models import Course

from MappingApps.product_course_mapping.models import ProductCourseMapping
from MappingApps.product_course_mapping.serializers import ProductCourseMappingSerializer


class TestProductCourseMappingSerializer(TestCase):

    def setUp(self):

        self.product = Product.objects.create(
            name="AWS Cloud",
            code="AWS01",
            description="Cloud product"
        )

        self.course = Course.objects.create(
            name="AWS Fundamentals",
            code="COURSE01",
            description="Intro course"
        )


    def test_valid_mapping(self):

        data = {
            "product": self.product.id,
            "course": self.course.id,
            "primary_mapping": True
        }

        serializer = ProductCourseMappingSerializer(data=data)

        self.assertTrue(serializer.is_valid())
        mapping = serializer.save()

        self.assertEqual(mapping.product, self.product)
        self.assertEqual(mapping.course, self.course)


    def test_duplicate_mapping_not_allowed(self):

        ProductCourseMapping.objects.create(
            product=self.product,
            course=self.course
        )

        data = {
            "product": self.product.id,
            "course": self.course.id
        }

        serializer = ProductCourseMappingSerializer(data=data)

        self.assertFalse(serializer.is_valid())


    def test_only_one_primary_mapping_per_product(self):

        ProductCourseMapping.objects.create(
            product=self.product,
            course=self.course,
            primary_mapping=True
        )

        new_course = Course.objects.create(
            name="AWS Advanced",
            code="COURSE02",
            description="Advanced course"
        )

        data = {
            "product": self.product.id,
            "course": new_course.id,
            "primary_mapping": True
        }

        serializer = ProductCourseMappingSerializer(data=data)

        self.assertFalse(serializer.is_valid())