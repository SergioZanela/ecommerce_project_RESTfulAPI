from rest_framework import serializers
from shop.models import Store, Product, Review


class StoreSerializer(serializers.ModelSerializer):
    owner = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Store
        fields = [
            "id", "owner", "name", "description", "created_at", "updated_at"
        ]
        read_only_fields = ["id", "owner", "created_at", "updated_at"]

    def get_owner(self, obj):
        return {"id": obj.owner.id, "username": obj.owner.username}


class ProductSerializer(serializers.ModelSerializer):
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
        return {"id": obj.store.id, "name": obj.store.name}

    def validate_store_id(self, value):
        """
        Only allow the vendor to add products to their own store.
        """
        request = self.context["request"]
        try:
            store = Store.objects.get(pk=value)
        except Store.DoesNotExist:
            raise serializers.ValidationError("Store not found.")

        if store.owner != request.user:
            raise serializers.ValidationError("You do not own this store.")

        return value

    def create(self, validated_data):
        store_id = validated_data.pop("store_id")
        store = Store.objects.get(pk=store_id)
        return Product.objects.create(store=store, **validated_data)


class ReviewSerializer(serializers.ModelSerializer):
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
        return {"id": obj.author.id, "username": obj.author.username}
