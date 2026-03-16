from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class ProductCourseMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all Product to course mappings",
        responses={
            200: ProductCourseMappingSerializer(many=True),
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def get(self, request):
        product_id = request.query_params.get("product_id")
        mappings = ProductCourseMapping.objects.filter(is_active=True)
        if product_id:
            mappings = mappings.filter(
                productcoursemapping__product_id=product_id
            )
        serializer = ProductCourseMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a Product to course mapping",
        request_body=ProductCourseMappingSerializer,
        responses={
            201: ProductCourseMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductCourseMappingDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return ProductCourseMapping.objects.get(pk=pk)
        except ProductCourseMapping.DoesNotExist:
            return Response({"error": "Mapping not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retrive a Product to course mapping using Id",
        responses={
            200: ProductCourseMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product to course mapping not found",
            )
        }
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = ProductCourseMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update a Product to course mapping",
        request_body=ProductCourseMappingSerializer,
        responses={
            200: ProductCourseMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product to course mapping not found",
            )
        }
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = ProductCourseMappingSerializer(mapping, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Partially update a Product to course mapping",
        request_body=ProductCourseMappingSerializer,
        responses={
            200: ProductCourseMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product to course mapping not found",
            )
        }
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a Product to course mapping",
        responses={
            204:"Deleted",
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product to course mapping not found",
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