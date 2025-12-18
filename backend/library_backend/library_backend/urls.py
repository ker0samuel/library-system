from django.urls import path
from library import views
from library.views import books_list, add_book, members_list


urlpatterns = [
    path('books/', books_list),
    path('books/add/', add_book),
    path('members/', members_list),
    path('books/update/<int:pk>/', views.update_book),
    path('books/delete/<int:pk>/', views.delete_book),
]
