from django.contrib import admin
from movies.models import Movie


class MovieAdmin(admin.ModelAdmin):
    ordering = ['name']
    search_fields = ['name']

admin.site.register(Movie)



