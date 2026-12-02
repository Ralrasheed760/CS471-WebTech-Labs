import os
import django
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "libraryproject.settings")
django.setup()

from apps.bookmodule.models import Book

if not Book.objects.exists():
    now = timezone.now()
    Book.objects.bulk_create([
        Book(title="Python Programming", author="John Smith", price=75.0, edition=2, quantity=8, rating=5, pubdate=now - timedelta(days=300)),
        Book(title="Web Technologies", author="Jane Brown", price=60.0, edition=1, quantity=5, rating=4, pubdate=now - timedelta(days=200)),
        Book(title="Database Systems", author="Mark Wilson", price=90.0, edition=3, quantity=4, rating=5, pubdate=now - timedelta(days=100)),
        Book(title="Learning Django", author="Sarah Lee", price=55.0, edition=1, quantity=7, rating=3, pubdate=now - timedelta(days=50)),
        Book(title="Algorithms", author="David Clark", price=85.0, edition=2, quantity=3, rating=4, pubdate=now - timedelta(days=20)),
    ])
    print("Created 5 sample books.")
else:
    print("Books already exist. Seed skipped.")
