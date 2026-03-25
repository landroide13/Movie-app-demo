from rest_framework import serializers
from movies.models import Movie
from movies.serializers import MovieSerializer
from .models import User

class UserSerializer(serializers.ModelSerializer):
    movies = MovieSerializer(many=True, read_only=True)
    
    class Meta:
        model = User
        fields = ['id','first_name','last_name','email','movies']

class UserMovieUpdateSerializer(serializers.ModelSerializer):
    movies = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Movie.objects.all()
    )

    class Meta:
        model = User
        fields = ["id", "email", "movies"]
        read_only_fields = ["id", "email"]











