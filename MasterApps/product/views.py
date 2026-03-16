from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Product
from .serializers import ProductSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class ProductListCreateAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="List all Products",
        responses={
            200: ProductSerializer(many=True),
            400:openapi.Response(
                description="Validation error",
            )
            }
    )
    def get(self, request):
        products = Product.objects.filter(is_active=True)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)
    
    @swagger_auto_schema(
        operation_summary="Create a Product",
        request_body=ProductSerializer,
        responses={
            201: ProductSerializer,
            400:openapi.Response(
                description="Validation error",
            )
        }
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

    @swagger_auto_schema(
        operation_summary="Retrieve a product by ID",
        responses={
            200: ProductSerializer,
            400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product not found",
            )
        }
    )

    def get(self, request, pk):
        product = self.get_object(pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product)
        return Response(serializer.data)

    @swagger_auto_schema(
            operation_summary="Update product completely",
            request_body=ProductSerializer,
            responses={
                200: ProductSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product not found",
            )
            }
        )
    def put(self, request, pk):
        product = self.get_object(pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
            operation_summary="Partially update product",
            request_body=ProductSerializer,
            responses={
                200: ProductSerializer,
                400:openapi.Response(
                description="Validation error",
            ),
                404:openapi.Response(
                description="Product not found",
            )
            }
        )
    def patch(self, request, pk):
        product = self.get_object(pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
            operation_summary="Delete a product",
            responses={
                204:"Deleted",
                404:openapi.Response(
                description="Product not found",
            )
            }
        )
    def delete(self, request, pk):
        product = self.get_object(pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        # product.delete()
        product.is_active = False
        product.save()
        return Response(status=204)