from rest_framework.test import APITestCase
from rest_framework import status

from MasterApps.product.models import Product
from MasterApps.course.models import Course
from MappingApps.product_course_mapping.models import ProductCourseMapping


class TestProductCourseMappingAPI(APITestCase):

    def setUp(self):

        self.product = Product.objects.create(
            name="EC2",
            code="EC201"
        )

        self.course = Course.objects.create(
            name="AWS Cloud Practitioner",
            code="AWSCP01"
        )

        self.url = "/api/product-course-mappings/"

    def test_create_product_course_mapping(self):

        data = {
            "product": self.product.id,
            "course": self.course.id,
            "primary_mapping": True
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ProductCourseMapping.objects.count(), 1)

    def test_list_product_course_mappings(self):

        ProductCourseMapping.objects.create(
            product=self.product,
            course=self.course,
            primary_mapping=True
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)