from rest_framework import serializers
from .models import CustomUser
from .models import Product

# Регистрация пользователя
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ('email', 'password', 'phone_number')

    def create(self, validated_data):
        return CustomUser.objects.create_user(**validated_data)

# Логин пользователя
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

# Сериализатор продукта
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
