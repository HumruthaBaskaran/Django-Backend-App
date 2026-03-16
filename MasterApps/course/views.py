from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Course
from .serializers import CourseSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class CourseListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all Courses",
        responses={
            200: CourseSerializer(many=True),
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def get(self, request):
        courses = Course.objects.filter(is_active=True)
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a Course",
        request_body=CourseSerializer,
        responses={
            201: CourseSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class CourseDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({"error": "Crouse not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retrieve a course by ID",
        responses={
            200: CourseSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course not found",
            )
        }
    )
    def get(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"error": "Not found"}, status=404)
        serializer = CourseSerializer(course)
        return Response(serializer.data)

    @swagger_auto_schema(
            operation_summary="Update course completely",
            request_body=CourseSerializer,
            responses={
                200: CourseSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course not found",
            )
            }
        )
    def put(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
            operation_summary="Partially update course",
            request_body=CourseSerializer,
            responses={
                200: CourseSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course not found",
            )
            }
        )
    def patch(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
            operation_summary="Delete a course",
            responses={
                204:"Deleted",
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Course not found",
            )
            }
        )
    def delete(self, request, pk):
        course = self.get_object(pk)
        # course.delete()
        course.is_active = False
        course.save()
        return Response(status=204)