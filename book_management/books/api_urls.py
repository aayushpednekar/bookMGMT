from django.urls import path, include
from rest_framework import DefaultRouters
from .api_views import BooksViewSet

router = DefaultRouters()
router.register(r'books', BooksViewSet)

urlpatterns = [
    path('', include(router.urls)),
]