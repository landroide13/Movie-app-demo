from django.urls import path, include
from api import views

urlpatterns = [
    path('movies/', views.MoviesViews.as_view()),
    path('movies/<int:pk>/', views.MovieDetailView.as_view()),

    path('users/', views.UserList.as_view()),
    path('users/<int:pk>/', views.UserDetail.as_view()),

    path("users/<int:pk>/movies/", views.UserMovieUpdateView.as_view(), name="user-movies"),
]









