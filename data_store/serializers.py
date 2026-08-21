from rest_framework import serializers
from .models import Author, Blog

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'gender', 'address', 'birth_date', 'join_date', 'email']

class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'title', 'description', 'language', 'author', 'date_created', 'read_by']