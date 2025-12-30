from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.BookListCreateView.as_view(), name='book-list'),
    path('books/create/', views.BookListCreateView.as_view(), name='book-create'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    path('books/update/<int:pk>/', views.BookDetailView.as_view(), name='book-update'),
    path('books/delete/<int:pk>/', views.BookDetailView.as_view(), name='book-delete'),
]
