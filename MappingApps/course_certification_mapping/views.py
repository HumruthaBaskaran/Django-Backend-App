from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class CourseCertificationMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all Course to certification mappings",
        responses={
            200: CourseCertificationMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def get(self, request):
        course_id = request.query_params.get("course_id")
        mappings = CourseCertificationMapping.objects.filter(is_active=True)
        if course_id:
            mappings = mappings.filter(
                coursecertificationmapping__course_id=course_id
            )
        serializer = CourseCertificationMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Creat a Course to certification mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={
            201: CourseCertificationMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseCertificationMappingDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return CourseCertificationMapping.objects.get(pk=pk)
        except CourseCertificationMapping.DoesNotExist:
            return Response({"error": "Mapping not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retrive a Course to certification mapping using Id",
        responses={
            200: CourseCertificationMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course to certification mapping not found",
            )
        }
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = CourseCertificationMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a Course to certification mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={
            200: CourseCertificationMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course to certification mapping not found",
            )
        }
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = CourseCertificationMappingSerializer(mapping, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Partially update a Course to certification mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={
            200: CourseCertificationMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course to certification mapping not found",
            )
        }
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = CourseCertificationMappingSerializer(
            mapping, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a Course to certification mapping",
        responses={
            204: "Deleted",
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course to certification mapping not found",
            )
        }
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        # mapping.delete()
        mapping.is_active = False
        mapping.save()
        return Response(status=204)