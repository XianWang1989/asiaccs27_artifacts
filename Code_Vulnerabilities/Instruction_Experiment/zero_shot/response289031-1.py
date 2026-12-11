from django.shortcuts import render
from django.db.models import Prefetch
from .models import Author, Book

def authors(request):
    # Prefetch only active books for each author
    active_books = Book.objects.filter(is_active=True, author__is_active=True)

    # Use prefetch_related to attach the filtered books to each author
    authors = Author.objects.filter(is_active=True).prefetch_related(
        Prefetch('book_set', queryset=active_books, to_attr='books')
    )

    return render(request, 'template.html', {'authors': authors})
