from django.test import TestCase
from MasterApps.course.models import Course
from MasterApps.course.serializers import CourseSerializer


class TestcourseSerializer(TestCase):

    def test_create_course(self):

        data = {
            "name": "AWS cloud course2",
            "code": "AWS3",
            "description": "Cloud course"
        }

        serializer = CourseSerializer(data=data)

        self.assertTrue(serializer.is_valid())

        course = serializer.save()

        self.assertEqual(course.name, "AWS cloud course2")
        self.assertEqual(course.code, "AWS3")
    
    def test_course_code_unique(self):

        Course.objects.create(
            name="AWS",
            code="AWS4",
            description="Cloud"
        )

        data = {
            "name": "Duplicate",
            "code": "AWS4",
            "description": "Test"
        }

        serializer = CourseSerializer(data=data)

        self.assertFalse(serializer.is_valid())