from django.shortcuts import render
from .models import Author, Book

def authors(request):
    _vars = {}
    authors = Author.objects.all()

    for author in authors:
        active_books = Book.objects.filter(
            author=author.pk,
            is_active=True,
            author__is_active=True
        ).order_by('-author__author_type__importance')

        # Attach books to the author instance manually
        author.books = active_books

    _vars['authors'] = authors
    return render(request, 'template.html', _vars)
