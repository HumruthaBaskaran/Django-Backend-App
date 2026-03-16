from rest_framework import serializers

from MappingApps.course_certification_mapping.models import CourseCertificationMapping
from MasterApps.certification.serializers import CertificationSerializer
from .models import Course

class CourseSerializer(serializers.ModelSerializer):

    certifications = serializers.SerializerMethodField()
    class Meta:
        model = Course
        fields = ["id", "name", "code", "certifications"]

    def get_certifications(self, obj):

        mappings = CourseCertificationMapping.objects.filter(course=obj)

        certifications = [m.certification for m in mappings]

        return CertificationSerializer(certifications, many=True).data
    def validate_code(self, value):
        queryset = Course.objects.filter(code=value)
        if self.instance:
                queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise serializers.ValidationError("Course with this code already exists")
        return value
    def validate(self, data):

        required_fields = ["name", "code"]

        for field in required_fields:
            if not data.get(field):
                raise serializers.ValidationError(
                    {field: f"{field} is required"}
                )

        return data