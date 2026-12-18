
from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required

from . import views


urlpatterns = [
    path("", views.home, name="home"),

    path("books/", views.book_list, name="book_list"),
    path("books/add/", views.book_add, name="book_add"),
    path(
        "books/<int:book_id>/",
        views.book_detail,
        name="book_detail",
    ),
    path(
        "books/<int:book_id>/edit/",
        views.book_edit,
        name="book_edit",
    ),
    path(
        "books/<int:book_id>/delete/",
        views.book_delete,
        name="book_delete",
    ),

    path("authors/", views.author_list, name="author_list"),
    path("authors/add/", views.author_add, name="author_add"),
    path(
        "authors/<int:author_id>/",
        views.author_detail,
        name="author_detail",
    ),
    path(
    "login/",
    auth_views.LoginView.as_view(
        template_name="registration/login.html",
    ),
    name="login",
),

    path("contact/", views.contact, name="contact"),
    path(
    "logout/",
    login_required(auth_views.LogoutView.as_view()),
    name="logout",
),
path(
    "register/",
    views.register,
    name="register",
),
path(
    "api/books/",
    views.book_api_list,
    name="book_api_list",
),

path(
    "api/books/<int:book_id>/",
    views.book_api_detail,
    name="book_api_detail",
),
]
