from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('products/', views.admin, name='products'),
    path('addproducts/', views.product_detail, name='product_detail'),
    path('delete_product/<int:product_id>/', views.delete_product, name='delete_product'),
    path('update_product/<int:product_id>/', views.update_product, name='update_product'),
    path('about/', views.about, name='about'),
    path('register/', views.register_user, name='register_user'),
    path('login/', views.login_user, name='login_user'),
    path('users_dashboard/', views.users_dashboard, name='users_dashboard'),
    path('logout/', views.logout_user, name='logout_user'),
]