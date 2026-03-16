from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Vendor
from .serializers import VendorSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi



class VendorListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all vendors",
        responses={
            200: VendorSerializer(many=True),
            400:openapi.Response(
                description="Invalid Filter",
            ) 
        }
    )
    def get(self, request):
        vendors = Vendor.objects.filter(is_active=True)
        serializer = VendorSerializer(vendors, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create a vendor",
        request_body=VendorSerializer,
        responses={
            201: VendorSerializer,
            400:openapi.Response(
                description="Invalid data",
                schema=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        "code": openapi.Schema(type=openapi.TYPE_ARRAY, items=openapi.Items(type=openapi.TYPE_STRING)),
                        "name": openapi.Schema(type=openapi.TYPE_ARRAY, items=openapi.Items(type=openapi.TYPE_STRING)),
                    }
                )
            )
        }
    )
    def post(self, request):
        serializer = VendorSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VendorHierarchyAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List Full Hierarchy",
        responses={
            200: VendorSerializer(many=True),
            400:openapi.Response(
                description="Invalid Filter",
            ) 
        }
    )
    def get(self, request, vendor_id):

        try:
            vendor = Vendor.objects.get(id=vendor_id)

        except Vendor.DoesNotExist:
            return Response(
                {"error": "Vendor not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = VendorSerializer(vendor)

        return Response(serializer.data)
class VendorDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Vendor.objects.get(pk=pk)
        except Vendor.DoesNotExist:
            return Response({"error": "Vendor not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retrieve a vendor by ID",
        responses={
            200: VendorSerializer,
            400:openapi.Response(
                description="Vendor not found",
            )
        }
    )
    def get(self, request, pk):
        vendor = self.get_object(pk)

        if not vendor:
            return Response({"error": "Vendor not found"}, status=404)

        serializer = VendorSerializer(vendor)
        return Response(serializer.data)

    @swagger_auto_schema(
            operation_summary="Update vendor completely",
            request_body=VendorSerializer,
            responses={
                200: VendorSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Vendor not found",
            )
            }
        )
    def put(self, request, pk):
        vendor = self.get_object(pk)

        if not vendor:
            return Response({"error": "Vendor not found"}, status=404)

        serializer = VendorSerializer(vendor, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)


    @swagger_auto_schema(
            operation_summary="Partially update vendor",
            request_body=VendorSerializer,
            responses={
                200: VendorSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Vendor not found",
            )
            }
        )
    def patch(self, request, pk):
        vendor = self.get_object(pk)

        if not vendor:
            return Response({"error": "Vendor not found"}, status=404)

        serializer = VendorSerializer(vendor, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
            operation_summary="Delete a vendor",
            responses={
                204:"Deleted",
                404:openapi.Response(
                description="Vendor not found",
            )
            }
        )
    def delete(self, request, pk):
        vendor = self.get_object(pk)

        if not vendor:
            return Response({"error": "Vendor not found"}, status=404)

        # vendor.delete()
        vendor.is_active = False
        vendor.save()
        return Response(status=204)