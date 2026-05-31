from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q
from django.core.paginator import Paginator
from myapp.models import BookModel
from .forms import BookForm

# Create your views here.
# def index(request):
#     return render(request, "index.html")


def book_list(request):
    books = BookModel.objects.all()
    return render(request, "index.html", {"books": books})


def book_detail(request, slug):
    book = get_object_or_404(BookModel, slug=slug)
    return render(request, "book_detail.html", {"book": book})


def about_me(request):
    return render(request, "aboutme.html")


def news(request):
    return render(request, "news.html")


# def book_create(request):
#     if request.method == "POST":
#         form = BookForm(request.POST, request.FILES)

#         if form.is_valid():
#             form.save()
#             return redirect("book_list")

#     else:
#         form = BookForm()
#     return render(request, "book_form.html", {"form": form})


# def book_update(request, slug):
#     book = get_object_or_404(BookModel, slug=slug)

#     if request.method == "POST":
#         form = BookForm(request.POST, request.FILES, instance=book)

#         if form.is_valid():
#             form.save()

#             return redirect("book_detail", slug=book.slug)

#     else:
#         form = BookForm(instance=book)

#     return render(request, "book_form.html", {"form": form, "book": book})


# def book_delete(request, slug):
#     book = get_object_or_404(BookModel, slug=slug)

#     if request.method == "POST":
#         book.delete()
#         return redirect("book_list")

#     return render(request, "book_confirm_delete,html", {"book": book})
