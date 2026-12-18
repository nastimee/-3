from django.contrib import admin
from django.urls import path
from gallery import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),          # страница 1
    path('artist/', views.artist, name='artist'),  # страница 2
]
