
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:product_id>/',views.product_detail,name='product_detail' ),
    path('cart/',views.cart_view,name='cart'),
    path('cart/add/<int:product_id>/',views.add_to_cart,name='add_to_cart'),
    path('cart/remove/<int:product_id>/',views.remove_from_cart,name='remove_from_cart'),
    path('checkout/',views.checkout_selection,name='checkout_selection'),
    path('api/products/',views.product_list_api,name='product_list_api'),
    path('api/categories/',views.category_list_api,name='category_list_api'),
    path('api/products/<int:product_id>/',views.product_detail_api,name='product_detail_api'),
    path('api/register/', views.register_api, name='register_api'),
    path('api/login/', views.login_api, name='login_api'),
]
