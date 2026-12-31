from django.contrib import admin
from .models import Director, Review


@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['title', 'release_year', 'director', 'genre', 'rating', 'running_time']
    list_filter = ['genre', 'director']
