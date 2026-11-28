from django.urls import path
from .import views
# from django.conf.urls.static import static
# from django.conf import settings

urlpatterns = [
    path('base',views.base,name='base'),
    path('',views.home,name='home'),
    path('signup',views.signup,name='signup'),
    path('login',views.login_view,name='login'),
    path('logout',views.logout_view,name='logout'),
    path('profile',views.profile,name='profile'),
    path('editprofile',views.edit_profile,name='edit_profile'),
    path('products',views.products,name='products'),
    path('accessories/', views.accessories, name='accessories'),
    path('checkout',views.checkout,name='checkout'),
    path('ca/<int:id>',views.cart,name='cart'),
    path('delete-cart-item/<int:id>/',views.delete_cart_item,name='delete_cart_item'),
    path('increase/<int:id>/',views.increase_quantity,name='increase_quantity'),
    path('decrease/<int:id>/',views.decrease_quantity,name='decrease_quantity'),
    path('place-order/', views.place_order, name='place_order'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('delete-order/<int:id>/',views.delete_order,name='delete_order'),
    path('product/<int:id>/',views.product_detail,name='product_detail'),
    path('checkout_details',views.checkout_details,name='checkout_details'),
    path('purchase_done',views.purchase_done,name='purchase_done'),
    path('wish-li',views.wish_list,name='wish_list'),
    path('add-to-wishlist/<int:id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('remove-wishlist/<int:id>/', views.remove_wishlist, name='remove_wishlist'),
    path("search/", views.search, name="search"),
]
