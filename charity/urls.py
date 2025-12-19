from django.urls import path
from . import views

urlpatterns = [
    path('', views.charity_list, name='charity_list'),
    path('add/', views.add_charity, name='add_charity'),
    path('<int:id>/', views.get_charity, name='get_charity')
]