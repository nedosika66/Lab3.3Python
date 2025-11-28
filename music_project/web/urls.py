# web/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.song_list, name='song_list'),
    path('song/<int:pk>/', views.song_detail, name='song_detail'),
    path('song/new/', views.song_edit, name='song_create'),
    path('song/<int:pk>/edit/', views.song_edit, name='song_edit'),
    path('song/<int:pk>/delete/', views.song_delete, name='song_delete'),
    path('external/', views.external_api_view, name='external_data'),
]