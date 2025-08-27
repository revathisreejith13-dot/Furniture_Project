from django.urls import path
from WebApp import views
urlpatterns = [
    path('Home/',views.home_page,name='Home'),
    path('all_products/',views.all_products,name='all_products'),
    path('single_product/<int:product_id>/',views.single_product,name='single_product'),
    path('Filtered_products/<cat_name>/',views.Filtered_products,name='Filtered_products'),
    path('Services/',views.Services,name='Services'),
    path('About_us/',views.About_us,name='About_us'),
    path('Contact_us/',views.Contact_us,name='Contact_us'),
    path('save_contact/',views.save_contact,name='save_contact'),
    path('user_registration/',views.user_registration,name='user_registration'),
    path('save_registration/',views.save_registration,name='save_registration'),
    path('user_login/',views.user_login,name='user_login'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('Cart/',views.cart,name='Cart'),
    path('save_to_cart/',views.save_to_cart,name='save_to_cart'),
    path('update_cart_quantity/<int:item_id>/',views.update_cart_quantity,name='update_cart_quantity'),
    path('delete_cart_item/<int:item_id>/',views.delete_cart_item,name='delete_cart_item'),
    path('Checkout/',views.Checkout,name='Checkout'),
    path('save_billing_items/',views.save_billing_items,name='save_billing_items'),
    path('Payment/',views.Payment,name='Payment'),
]