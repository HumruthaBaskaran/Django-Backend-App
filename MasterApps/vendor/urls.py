from django.urls import path
from .views import VendorListCreateAPIView, VendorDetailAPIView,VendorHierarchyAPIView

urlpatterns = [
    path("vendors/", VendorListCreateAPIView.as_view()),
    path("vendors/<int:pk>/", VendorDetailAPIView.as_view()),
    path("vendors/<int:vendor_id>/full-hierarchy/", VendorHierarchyAPIView.as_view())
]