
from django.shortcuts import render


def home(request):
    return render(
        request,
        "biblioteka/home.html",
    )


def book_list(request):
    books = [
        {
            "title": "Solaris",
            "author": "Stanisław Lem",
            "year": 1961,
            "available": True,
            "category": "Science Fiction",
        },
        {
            "title": "Lalka",
            "author": "Bolesław Prus",
            "year": 1890,
            "available": False,
            "category": "Fiction",
        },
        {
            "title": "Hobbit",
            "author": "J.R.R. Tolkien",
            "year": 1937,
            "available": True,
            "category": "Fantasy",
        },
    ]

    context = {
        "books": books,
    }

    return render(
        request,
        "biblioteka/book_list.html",
        context,
    )


def author_list(request):
    authors = [
        "Stanisław Lem",
        "Bolesław Prus",
        "J.R.R. Tolkien",
    ]

    context = {
        "authors": authors,
    }

    return render(
        request,
        "biblioteka/author_list.html",
        context,
    )


def contact(request):
    return render(
        request,
        "biblioteka/contact.html",
    )

