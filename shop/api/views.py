"""REST API views for products, stores, orders, and reviews."""

from django.contrib.auth import get_user_model
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from shop.models import Store, Product, Review, Profile
from .serializers import StoreSerializer, ProductSerializer, ReviewSerializer
from .permissions import IsVendor, IsStoreOwner, IsProductStoreOwner

User = get_user_model()


class VendorListAPIView(generics.ListAPIView):
    """
    List all vendor users for authenticated users.

    Endpoint:
        GET /api/vendors/
    """
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        vendors = User.objects.filter(
            profile__role=Profile.ROLE_VENDOR
        ).order_by("username")
        data = [{"id": v.pk, "username": v.username} for v in vendors]
        return Response(data)


class VendorStoresAPIView(generics.ListAPIView):
    """
    List stores for a specific vendor.

    Endpoint:
        GET /api/vendors/<vendor_id>/stores/
    """
    permission_classes = [IsAuthenticated]
    serializer_class = StoreSerializer

    def get_queryset(self):  # type: ignore
        vendor_id = self.kwargs["vendor_id"]
        return Store.objects.filter(owner_id=vendor_id).order_by("-created_at")


class StoreListCreateAPIView(generics.ListCreateAPIView):
    """
    List all stores or create a new store for the authenticated vendor.

    Endpoints:
        GET /api/stores/
        POST /api/stores/
    """
    serializer_class = StoreSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsVendor()]
        return [IsAuthenticated()]

    def get_queryset(self):  # type: ignore
        return Store.objects.all().order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class StoreProductsAPIView(generics.ListCreateAPIView):
    """
    List store products or create a product in a vendor-owned store.

    Endpoints:
        GET /api/stores/<store_id>/products/
        POST /api/stores/<store_id>/products/
    """
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsVendor(), IsStoreOwner()]
        return [IsAuthenticated()]

    def get_queryset(self):  # type: ignore
        store_id = self.kwargs["store_id"]
        return Product.objects.filter(
            store_id=store_id
        ).order_by("-created_at")

    def create(self, request, *args, **kwargs):
        """Create a product using the store ID from the URL."""
        data = request.data.copy()
        data["store_id"] = kwargs["store_id"]

        serializer = self.get_serializer(
            data=data, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        product = serializer.save()

        return Response(self.get_serializer(product).data, status=201)


class ProductReviewsAPIView(generics.ListAPIView):
    """
    List reviews for a product in a vendor-owned store.

    Endpoint:
        GET /api/products/<product_id>/reviews/
    """
    permission_classes = [IsAuthenticated, IsVendor, IsProductStoreOwner]
    serializer_class = ReviewSerializer

    def get_queryset(self):  # type: ignore
        product_id = self.kwargs["product_id"]
        return Review.objects.filter(
            product_id=product_id
        ).order_by("-created_at")
