from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Certification
from .serializers import CertificationSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class CertificationListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all Certifications",
        responses={
            200: CertificationSerializer(many=True),
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def get(self, request):
        certifications = Certification.objects.filter(is_active=True)
        serializer = CertificationSerializer(certifications, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a Certification",
        request_body=CertificationSerializer,
        responses={
            201: CertificationSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CertificationDetailAPIView(APIView):


    def get_object(self, pk):
        try:
            return Certification.objects.get(pk=pk)
        except Certification.DoesNotExist:
            return Response({"error": "Certification not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retrieve a certification by ID",
        responses={
            200: CertificationSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Certification not found",
            )
        }
    )
    def get(self, request, pk):
        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)

        serializer = CertificationSerializer(certification)
        return Response(serializer.data)


    @swagger_auto_schema(
            operation_summary="Update certification completely",
            request_body=CertificationSerializer,
            responses={
                200: CertificationSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Certification not found",
            )
            }
        )
    def put(self, request, pk):
        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)

        serializer = CertificationSerializer(certification, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)


    @swagger_auto_schema(
            operation_summary="Partially update certification",
            request_body=CertificationSerializer,
            responses={
                200: CertificationSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Certification not found",
            )
            }
        )
    def patch(self, request, pk):
        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)

        serializer = CertificationSerializer(certification, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
            operation_summary="Delete a certification",
            responses={
                204:"Deleted",
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Certification not found",
            )
            }
        )
    def delete(self, request, pk):
        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=404)

        # certification.delete()
        certification.is_active = False
        certification.save()
        return Response(status=204)