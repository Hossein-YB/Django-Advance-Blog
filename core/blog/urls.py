from django.urls import path
from . import views


urlpatterns = [
    path('', views.IndexView.as_view(), name="index_view"),
    path('posts/', views.ListPostView.as_view(), name="list_post_view"),
]