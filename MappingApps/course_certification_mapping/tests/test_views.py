from rest_framework.test import APITestCase
from rest_framework import status

from MasterApps.course.models import Course
from MasterApps.certification.models import Certification
from MappingApps.course_certification_mapping.models import CourseCertificationMapping


class TestCourseCertificationMappingAPI(APITestCase):

    def setUp(self):

        self.course = Course.objects.create(
            name="AWS Cloud Practitioner",
            code="AWSCP01"
        )

        self.certification = Certification.objects.create(
            name="AWS Certification",
            code="AWSCERT01"
        )

        self.url = "/api/course-certification-mappings/"

    def test_create_course_certification_mapping(self):

        data = {
            "course": self.course.id,
            "certification": self.certification.id,
            "primary_mapping": True
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CourseCertificationMapping.objects.count(), 1)

    def test_list_course_certification_mappings(self):

        CourseCertificationMapping.objects.create(
            course=self.course,
            certification=self.certification,
            primary_mapping=True
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)