"""Views for displaying a buyer's order history."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Order


@login_required
def my_orders(request):
    """Display the logged-in user's orders, newest first."""
    orders = (
        Order.objects.filter(buyer=request.user)
        .order_by("-created_at")
        .prefetch_related("items")
    )

    return render(request, "orders/my_orders.html", {"orders": orders})
