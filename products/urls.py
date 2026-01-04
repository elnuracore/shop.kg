from django.urls import path
from . import views

urlpatterns = [
    path('korean_food/', views.korean_food),
    path('time/', views.time),
    path('me/', views.me),
]