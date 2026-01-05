from django.urls import path
from . import views

urlpatterns = [
    path('korean_food/', views.korean_food),
    path('time/', views.time),
    path('me/', views.me),

    path('product_list/', views.product),
    path('product_list/<int:id>/', views.product_detail),
]