"""Serializers for stores, products, and reviews in the REST API."""

from rest_framework import serializers
from shop.models import Store, Product, Review


class StoreSerializer(serializers.ModelSerializer):
    """Serialize store data for API responses and input validation."""
    owner = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Store
        fields = [
            "id", "owner", "name", "description", "created_at", "updated_at"
        ]
        read_only_fields = ["id", "owner", "created_at", "updated_at"]

    def get_owner(self, obj):
        """Return a simplified representation of the store owner."""
        return {"id": obj.owner.id, "username": obj.owner.username}


class ProductSerializer(serializers.ModelSerializer):
    """Serialize product data and validate store ownership on creation."""
    store_id = serializers.IntegerField(write_only=True, required=True)
    store = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "store_id", "store", "name", "description", "price",
            "is_active", "created_at"
        ]
        read_only_fields = ["id", "store", "created_at"]

    def get_store(self, obj):
        """Return a simplified representation of the related store."""
        return {"id": obj.store.id, "name": obj.store.name}

    def validate_store_id(self, value):
        """Allow product creation only for stores owned by the vendor."""
        request = self.context["request"]
        try:
            store = Store.objects.get(pk=value)
        except Store.DoesNotExist:
            raise serializers.ValidationError("Store not found.")

        if store.owner != request.user:
            raise serializers.ValidationError("You do not own this store.")

        return value

    def create(self, validated_data):
        """Create a product using the validated store identifier."""
        store_id = validated_data.pop("store_id")
        store = Store.objects.get(pk=store_id)
        return Product.objects.create(store=store, **validated_data)


class ReviewSerializer(serializers.ModelSerializer):
    """Serialize product reviews for API responses."""
    author = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Review
        fields = [
            "id", "product", "author", "rating", "comment",
            "verified", "created_at"
        ]
        read_only_fields = [
            "id", "product", "author", "verified", "created_at"
        ]

    def get_author(self, obj):
        """Return a simplified representation of the review author."""
        return {"id": obj.author.id, "username": obj.author.username}
