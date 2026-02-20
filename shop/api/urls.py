from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from .views import (
    VendorListAPIView,
    VendorStoresAPIView,
    StoreListCreateAPIView,
    StoreProductsAPIView,
    ProductReviewsAPIView,
)

urlpatterns = [
    # Token login (POST username/password -> token)
    path("auth/token/", obtain_auth_token, name="api_token_auth"),

    # Buyers + vendors
    path("vendors/", VendorListAPIView.as_view(), name="api_vendors_list"),
    path(
        "vendors/<int:vendor_id>/stores/",
        VendorStoresAPIView.as_view(),
        name="api_vendor_stores",
    ),

    # Stores (list + create)
    path(
        "stores/",
        StoreListCreateAPIView.as_view(),
        name="api_stores_list_create",
    ),

    # Products per store (list + create)
    path(
        "stores/<int:store_id>/products/",
        StoreProductsAPIView.as_view(),
        name="api_store_products",
    ),

    # Vendor-only: reviews for product (only for their own store)
    path(
        "products/<int:product_id>/reviews/",
        ProductReviewsAPIView.as_view(),
        name="api_product_reviews",
    ),
]
