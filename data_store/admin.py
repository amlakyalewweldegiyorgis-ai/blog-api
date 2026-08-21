from django.contrib import admin
from .models import Author, Blog

# Register your models here.
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    search_fields = ['name']
    list_per_page = 10


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    search_fields = ['title']
    list_filter = ['date_created', 'language', 'author__name']
    list_per_page = 10