from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('games/<int:game_id>/', views.game_detail, name='game_detail'),
    path('games/<int:game_id>/add/', views.add_to_list, name='add_to_list'),
    path('games/<int:game_id>/remove/', views.remove_from_list, name='remove_from_list'),
    path('games/<int:game_id>/update/', views.update_status, name='update_status'),
]