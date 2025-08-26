from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.getList,name="getList"),
    path('create', views.createData,name="createData"),
    path('get/<int:pk>', views.getSingle,name="getSingle"),
]