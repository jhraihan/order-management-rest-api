from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile,Category,Product,Customer,Order,OrderCart

class RegisterSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(max_length=20,write_only=True)
    first_name = serializers.CharField(required=True)
    
    class Meta:
        model = User
        fields = ['username','password','phone','first_name','last_name']
        extra_kwargs = {'password': {'write_only': True}}
    
    def create(self, validated_data):
        print(validated_data)
        phone = validated_data.pop('phone')
        print(validated_data)
        first_name = validated_data.pop('first_name')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            first_name=first_name
        )
        Profile.objects.create(user=user, phone=phone)
        return user

class LoginSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=20,write_only=True, required=True)
    password = serializers.CharField(write_only=True, required=True)

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = 'id','name','description','price','category','is_active'

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = 'user','phone'

class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    class Meta:
        model = Product
        fields = 'id','name','description','price','category','is_active'

class OrderCartSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    class Meta:
        model = OrderCart
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    # order_cart = OrderCartSerializer(many=True,read_only=True)
    class Meta:
        model = Order
        fields = '__all__'

