from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register('authors', viewset=views.AuthorViewSet, basename='author')
router.register('blogs', viewset=views.BlogViewSet, basename='blog')

urlpatterns = router.urls