from django.shortcuts import render
from backend.models import Profile,Category,Product,Order,OrderCart
from backend.serializers import RegisterSerializer,LoginSerializer,CategorySerializer,ProductSerializer,OrderCartSerializer,OrderSerializer
from django.contrib.auth.models import User
from rest_framework import generics,viewsets,status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class LoginView(APIView):
    def post(self,request):
        serializer = LoginSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone']
        password = serializer.validated_data['password']

        try:
            profile = Profile.objects.get(phone=phone)
            user = profile.user
        except Profile.DoesNotExist:
            return Response({'error' : 'Invalid phone or password'}, status = status.HTTP_401_UNAUTHORIZED)
        if not user.check_password(password):
            return Response({'error' : 'invalid password'}, status=status.HTTP_401_UNAUTHORIZED)
        token = get_tokens_for_user(user)
        return Response({
            'message' : 'Login Successful',
            'token' : token,
            'username' : user.username,
            'first_name' : user.first_name,
        })
    
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh' : str(refresh),
        'access' : str(refresh.access_token)
    }

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        user = request.user
        user_data = {
            'user_id' : user.id,
            'user_name' : user.username,
            'email' : user.email,
            'first_name' : user.first_name,
            'last_name' : user.last_name
        }
        return Response({
            'message' : 'successfully fetched this user',
            'user' : user_data
        })
    
class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

class ProductListView(generics.ListCreateAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

class ProductRetrieveView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer

class OrderCartView(generics.ListCreateAPIView):
    queryset = OrderCart.objects.filter(is_active=True)
    serializer_class = OrderCartSerializer

class OrderView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
