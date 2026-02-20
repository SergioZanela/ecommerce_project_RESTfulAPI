# Modified and fixed: Buyers can only post reviews for products
# they have purchased.

"""
shop.views_public_products

Public product views:
- public_product_detail: show a product + reviews
- buyers can only review products they have purchased
"""

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReviewForm
from .models import OrderItem, Product, Review


def _buyer_has_purchased_product(user, product: Product) -> bool:
    """Return True if the user has purchased the product.

    A purchase exists when an OrderItem links the buyer to the product.
    """
    if not user.is_authenticated:
        return False

    return OrderItem.objects.filter(
        order__buyer=user,
        product=product,
    ).exists()


def public_product_detail(request, product_id: int):
    """Display product details and handle review submission.

    Only buyers who have purchased the product can submit reviews.
    """
    product = get_object_or_404(Product, id=product_id, is_active=True)

    reviews = Review.objects.filter(
        product=product
    ).order_by("-created_at")

    form = ReviewForm()

    # Used by template to show/hide review form
    can_review = _buyer_has_purchased_product(request.user, product)

    # Handle review POST
    if request.method == "POST":

        if not request.user.is_authenticated:
            messages.error(
                request,
                "You must be logged in as a buyer to leave a review.",
            )
            return redirect("login")

        # role check (buyer only)
        try:
            role = request.user.profile.role
        except Exception:
            role = None

        if role != "buyer":
            messages.error(request, "Only buyers can leave reviews.")
            return redirect(
                "public_product_detail",
                product_id=product.pk
            )

        # BLOCK reviews if product not purchased
        if not can_review:
            messages.error(
                request,
                "You can only review products you have purchased.",
            )
            return redirect(
                "public_product_detail",
                product_id=product.pk
            )

        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.author = request.user
            review.verified = True
            review.save()

            messages.success(request, "Review posted.")
            return redirect(
                "public_product_detail",
                product_id=product.pk
            )

    return render(
        request,
        "shop/public/products/detail.html",
        {
            "product": product,
            "reviews": reviews,
            "form": form,
            "can_review": can_review,
        },
    )
