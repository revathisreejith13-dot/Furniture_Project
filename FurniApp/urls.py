from django.urls import path
from FurniApp import views

urlpatterns=[
           path('index/',views.index,name='index'),
           path('category/',views.category,name='category'),
           path('save_category/',views.save_category,name='save_category'),
           path('Display_category/',views.Display_category,name='Display_category'),
           path('edit_category/<int:category_id>/',views.edit_category,name='edit_category'),
           path('update_category/<int:cat_id>/',views.update_category,name='update_category'),
           path('delete_category/<int:c_id>/',views.delete_category,name='delete_category'),
           path('product/',views.product,name='product'),
           path('save_product/',views.save_product,name='save_product'),
           path('Display_product/',views.Display_product,name='Display_product'),
           path('edit_product/<int:p_id>/',views.edit_product,name='edit_product'),
           path('update_product/<int:pro_id>/',views.update_product,name='update_product'),
           path('delete_product/<int:p_id>/',views.delete_product,name='delete_product'),
           path('admin_page/',views.admin_page,name='admin_page'),
           path('admin_login/',views.admin_login,name='admin_login'),
           path('admin_logout/',views.admin_logout,name='admin_logout'),
           path('Contact/',views.Contact,name='Contact'),

    ]
