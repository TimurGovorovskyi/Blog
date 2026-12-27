from django.urls import path
from . import views

urlpatterns = [
    path('authors/<int:author_id>/posts/', views.author_posts, name='author_posts'),
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
    path('', views.post_list, name='blog/post_list'),
]
