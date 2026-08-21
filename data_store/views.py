from rest_framework.viewsets import ModelViewSet

from .models import Author, Blog
from .pagination import TenItemPerPage
from .serializers import AuthorSerializer, BlogSerializer


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    pagination_class = TenItemPerPage
        
class BlogViewSet(ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    pagination_class = TenItemPerPage