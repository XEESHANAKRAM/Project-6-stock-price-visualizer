from django.contrib import admin
from django.urls import path
from stockapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='stock_visualizer'),
]