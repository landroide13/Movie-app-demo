from django.shortcuts import render
from accounts.serializers import UserMovieUpdateSerializer, UserSerializer
from movies.models import Movie
from movies.serializers import MovieSerializer
from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter 
from accounts.models import User


class MoviesViews(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieDetailView(generics.RetrieveUpdateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    lookup_field = 'pk'


class UserList(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'pk'

class UserMovieUpdateView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserMovieUpdateSerializer
    lookup_field = 'pk'