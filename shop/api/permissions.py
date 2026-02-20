from rest_framework.permissions import BasePermission
from shop.models import Profile, Store, Product


class IsVendor(BasePermission):
    """
    Allows access only to authenticated users who are vendors.
    """

    def has_permission(self, request, view) -> bool:  # type: ignore
        user = request.user
        if not user or not user.is_authenticated:
            return False

        try:
            return bool(user.profile.role == Profile.ROLE_VENDOR)
        except Exception:
            return False


class IsStoreOwner(BasePermission):
    """
    Allows access only if the authenticated user owns the store in the URL.
    Expects URL kwarg: store_id
    """

    def has_permission(self, request, view) -> bool:  # type: ignore
        store_id = view.kwargs.get("store_id")
        if not store_id:
            return False

        try:
            store = Store.objects.get(pk=store_id)
        except Store.DoesNotExist:
            return False

        is_authenticated = request.user.is_authenticated
        is_owner = store.owner == request.user
        return bool(is_authenticated and is_owner)


class IsProductStoreOwner(BasePermission):
    """
    Allows access only if the authenticated user owns the store of the
    product in the URL.
    Expects URL kwarg: product_id
    """

    def has_permission(self, request, view) -> bool:  # type: ignore
        product_id = view.kwargs.get("product_id")
        if not product_id:
            return False

        try:
            product = Product.objects.select_related("store").get(
                pk=product_id
            )
        except Product.DoesNotExist:
            return False

        is_authenticated = request.user.is_authenticated
        is_owner = product.store.owner == request.user
        return bool(is_authenticated and is_owner)
