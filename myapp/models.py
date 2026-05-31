from django.db import models
from django.contrib.auth.models import User
from .base_models import TimeStampModel
from taggit.managers import TaggableManager
from django.utils.text import slugify
from django.contrib import admin

# Create your models here.


class BookModel(TimeStampModel):

    STATUS_CHOICES = [
        ("ongoing", "Ongoing"),
        ("completed", "Completed"),
        ("hiatus", "Hiatus"),
    ]

    GENRE_CHOICES = [
        ("romance", "Romance"),
        ("fantasy", "Fantasy"),
        ("mystery", "Mystery"),
        ("thriller", "Thriller"),
        ("horror", "Horror"),
        ("sci-fi", "Sci-Fi"),
        ("fanfiction", "Fanfiction"),
        ("drama", "Drama"),
        ("comedy", "Comedy"),
        ("action", "Action"),
        ("other", "Other"),
    ]

    slug = models.SlugField(
        max_length=100,
        blank=True,
    )

    title = models.CharField(max_length=255)

    genre = models.CharField(
        max_length=50,
        choices=GENRE_CHOICES,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ongoing",
    )

    synopsis = models.TextField()

    tags = TaggableManager(blank=True)

    image = models.ImageField(
        upload_to="temp/",
        blank=True,
        null=True,
    )

    image_supabase = models.CharField(
        max_length=500,
        blank=True,
        null=True,
    )

    wattpad_link = models.URLField(blank=True, null=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Book"
        verbose_name_plural = "Books"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
