from rest_framework import serializers
from .models import Certification

class CertificationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Certification
        fields = ["id", "name", "code"]

    def validate_code(self, value):
        queryset = Certification.objects.filter(code=value)
        if self.instance:
                queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise serializers.ValidationError("Certification with this code already exists")
        return value
    def validate(self, data):

        required_fields = ["name", "code"]

        for field in required_fields:
            if not data.get(field):
                raise serializers.ValidationError(
                    {field: f"{field} is required"}
                )

        return data