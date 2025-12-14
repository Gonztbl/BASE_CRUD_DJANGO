from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('create/',views.create_view,name='create_view'),
    path('create/submit/',views.create_employee,name='create_employee'),
    path('update/<int:pk>/',views.updateview,name='update_view'),   
    path('update/<int:pk>/submit/',views.update_employee,name='update_employee'),
    path('delete/<int:pk>/',views.delete_view,name='delete_view'),      
    path('delete/<int:pk>/submit/',views.delete_employee,name='delete_employee'),
     
    ]