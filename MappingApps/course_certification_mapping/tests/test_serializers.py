from django.test import TestCase

from MasterApps.course.models import Course
from MasterApps.certification.models import Certification

from MappingApps.course_certification_mapping.models import CourseCertificationMapping
from MappingApps.course_certification_mapping.serializers import CourseCertificationMappingSerializer


class TestCourseCertificationMappingSerializer(TestCase):

    def setUp(self):

        self.course = Course.objects.create(
            name="AWS Fundamentals",
            code="COURSE01",
            description="Intro course"
        )

        self.certification = Certification.objects.create(
            name="AWS Practitioner",
            code="CERT01",
            description="Entry certification"
        )


    def test_valid_mapping(self):

        data = {
            "course": self.course.id,
            "certification": self.certification.id,
            "primary_mapping": True
        }

        serializer = CourseCertificationMappingSerializer(data=data)

        self.assertTrue(serializer.is_valid())
        mapping = serializer.save()

        self.assertEqual(mapping.course, self.course)
        self.assertEqual(mapping.certification, self.certification)


    def test_duplicate_mapping_not_allowed(self):

        CourseCertificationMapping.objects.create(
            course=self.course,
            certification=self.certification
        )

        data = {
            "course": self.course.id,
            "certification": self.certification.id
        }

        serializer = CourseCertificationMappingSerializer(data=data)

        self.assertFalse(serializer.is_valid())


    def test_only_one_primary_certification_per_course(self):

        CourseCertificationMapping.objects.create(
            course=self.course,
            certification=self.certification,
            primary_mapping=True
        )

        new_cert = Certification.objects.create(
            name="AWS Architect",
            code="CERT02",
            description="Architect cert"
        )

        data = {
            "course": self.course.id,
            "certification": new_cert.id,
            "primary_mapping": True
        }

        serializer = CourseCertificationMappingSerializer(data=data)

        self.assertFalse(serializer.is_valid())