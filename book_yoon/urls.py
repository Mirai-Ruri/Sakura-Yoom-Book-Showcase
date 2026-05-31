"""
URL configuration for book_yoon project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path("admin/", admin.site.urls),
    # path("", views.index),
    path("", views.book_list, name="book_list"),
    path("books/<slug:slug>", views.book_detail, name="book_detail"),
    path("about_me/", views.about_me, name="about_me"),
    path("news/", views.news, name="news")
    # path("books/<slug:slug>/update/", views.book_update, name="book_update"),
    # path("books/<slug:slug>/delete/", views.book_delete, name="book_delete"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
