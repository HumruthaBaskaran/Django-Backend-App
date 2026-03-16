from django.test import TestCase
from MasterApps.certification.models import Certification
from MasterApps.certification.serializers import CertificationSerializer


class TestcertificationSerializer(TestCase):

    def test_create_certification(self):

        data = {
            "name": "C Programing",
            "code": "CP1",
            "description": "Programing certification"
        }

        serializer = CertificationSerializer(data=data)

        self.assertTrue(serializer.is_valid())

        certification = serializer.save()

        self.assertEqual(certification.name, "C Programing")
        self.assertEqual(certification.code, "CP1")
    
    def test_certification_code_unique(self):

        Certification.objects.create(
            name="AWS",
            code="AWS001",
            description="Cloud"
        )

        data = {
            "name": "Duplicate",
            "code": "AWS001",
            "description": "Test"
        }

        serializer = CertificationSerializer(data=data)

        self.assertFalse(serializer.is_valid())