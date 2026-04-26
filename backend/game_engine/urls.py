from django.urls import path
from . import views

urlpatterns = [
    path('game/new', views.new_game),
    path('game/<int:id>', views.game_state),
    path('game/<int:id>/guess', views.guess_letter),
]