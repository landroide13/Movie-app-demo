from django.db import models
from movies.models import Movie
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    movies = models.ManyToManyField(Movie, blank=True)




