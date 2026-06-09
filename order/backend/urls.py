from django.urls import path
from . import views

urlpatterns = [
    path('login/',views.LoginView.as_view(), name='login'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('profile/', views.ProfileView.as_view(),name='profile'),
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('products/', views.ProductListView.as_view(), name='product-list'),
    path('products/<int:pk>/', views.ProductRetrieveView.as_view(), name='product-details'),
    path('order-cart/', views.OrderCartView.as_view(), name='order-cart'),
    path('order/', views.OrderView.as_view(), name='order')
    ]
