from django import forms
from .models import BookModel


class BookForm(forms.ModelForm):
    class Meta:
        model = BookModel

        fields = [
            "title",
            "genre",
            "status",
            "synopsis",
            "tags",
            "image",
            "wattpad_link",
        ]
