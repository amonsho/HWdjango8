from django.urls import path
from .views import home,add_products,list_products,update_products,delete_products,details_products

urlpatterns = [
    path('home/',home,name='home'),
    path('add_p/',add_products,name='add_p'),
    path('get_p/',list_products,name='get_p'),
    path('update_p/<int:id>',update_products,name='update_p'),
    path('delete_p/<int:id>',delete_products,name='delete_p'),
    path('details_p/<int:id>',details_products,name='details_p')
]