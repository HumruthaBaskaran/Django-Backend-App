from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from MasterApps.course.models import Course


class TestCourseAPI(APITestCase):

    def test_create_course(self):

        url = "/api/courses/"

        data = {
            "name": "Google Python course",
            "code": "GP1",
            "description": "Cloud course"
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_courses(self):

        Course.objects.create(name="AWS course", code="AWS2")

        response = self.client.get("/api/courses/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
    def test_filter_products_by_course(self):

        response = self.client.get("/api/products/?course_id=2")

        self.assertEqual(response.status_code, 200)