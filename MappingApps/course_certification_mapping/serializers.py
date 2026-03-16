from MasterApps.certification.models import Certification
from MasterApps.course.models import Course
from rest_framework import serializers
from .models import CourseCertificationMapping


class CourseCertificationMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = CourseCertificationMapping
        fields = "__all__"

    def validate(self, data):
        course = data.get("course")
        certification = data.get("certification")

        # duplicate check

        duplicate_qs = CourseCertificationMapping.objects.filter(
            course=course,
            certification=certification
        )
        
        if self.instance:
            duplicate_qs = duplicate_qs.exclude(id=self.instance.id)

        if duplicate_qs.exists():
            raise serializers.ValidationError(
                "This course and certification mapping already exists."
            )
        
        primary = data.get("primary_mapping")

        # Primary mapping existance check
        if primary:

            queryset = CourseCertificationMapping.objects.filter(
                course=course,
                primary_mapping=True
            )

            if self.instance:
                queryset = queryset.exclude(id=self.instance.id)

            if queryset.exists():
                raise serializers.ValidationError(
                    "Couser already has a primary certification"
                )
        # Certification existence check
        if not Certification.objects.filter(id=certification.id).exists():
            raise serializers.ValidationError(
                {"Certification": "Invalid Certification ID"}
            )

        # Course existence check
        if not Course.objects.filter(id=course.id).exists():
            raise serializers.ValidationError(
                {"Course": "Invalid Course ID"}
            )

        return data