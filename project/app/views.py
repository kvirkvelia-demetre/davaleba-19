from django.shortcuts import render
from django.db.models import Count, Avg, Max, Min, Sum, F, Q
from .models import Author, Book, Publisher


def books(request):

    authors = Author.objects.annotate(books_count=Count('book'))
    for author in authors:
        print(f"{author.name} : {author.books_count}")

    context = {

    }

    return render(request, "books.html", context)