from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "price", "edition"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "field"}),
            "author": forms.TextInput(attrs={"class": "field"}),
            "price": forms.NumberInput(attrs={"class": "field", "step": "0.01", "min": "0"}),
            "edition": forms.NumberInput(attrs={"class": "field", "min": "1"}),
        }

    def clean_title(self):
        value = self.cleaned_data["title"].strip()
        if not value:
            raise forms.ValidationError("Title is required.")
        return value

    def clean_author(self):
        value = self.cleaned_data["author"].strip()
        if not value:
            raise forms.ValidationError("Author is required.")
        return value

    def clean_price(self):
        value = self.cleaned_data["price"]
        if value < 0:
            raise forms.ValidationError("Price cannot be negative.")
        return value

    def clean_edition(self):
        value = self.cleaned_data["edition"]
        if value < 1:
            raise forms.ValidationError("Edition must be at least 1.")
        return value
