from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter

from .serializer import CategorySerializer,BookSerializer
from .models import Category,Book,Comment


class BookViewSet(ModelViewSet):
    queryset = Book.objects.prefetch_related('comments').all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['category']
    search_fields = ['title', 'comment']
    ordering_fields = ['id','price']


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
