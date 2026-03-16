from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class VendorProductMappingListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all Vendor to product mappings",
        responses={
            200: VendorProductMappingSerializer(many=True),
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def get(self, request):
        vendor_id = request.query_params.get("vendor_id")
        mappings = VendorProductMapping.objects.filter(is_active=True)
        if vendor_id:
            mappings = mappings.filter(
                vendorproductmapping__vendor_id=vendor_id
            )
        serializer = VendorProductMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a Vendor to product mapping",
        request_body=VendorProductMappingSerializer,
        responses={
            201: VendorProductMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorProductMappingDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return VendorProductMapping.objects.get(pk=pk)
        except VendorProductMapping.DoesNotExist:
            return Response({"error": "Mapping not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retive a Vendor to product mapping using Id",
        responses={
            200: VendorProductMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Vendor to product mapping not found",
            )
        }
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = VendorProductMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Upadate a Vendor to product mapping",
        request_body=VendorProductMappingSerializer,
        responses={
            200: VendorProductMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Vendor to product mapping not found",
            )
        }
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = VendorProductMappingSerializer(mapping, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Partially update a Vendor to product mapping",
        request_body=VendorProductMappingSerializer,
        responses={
            200: VendorProductMappingSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Vendor to product mapping not found",
            )
        }
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        operation_summary="Delete a Vendor to product mapping",
        responses={
            204:"Deleted",
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Vendor to product mapping not found",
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