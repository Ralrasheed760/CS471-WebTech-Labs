from datetime import date, datetime
from django.utils import timezone
from apps.bookmodule.models import Publisher, Author, Book

Book.objects.all().delete()
Author.objects.all().delete()
Publisher.objects.all().delete()

p1 = Publisher.objects.create(name="Modern Publishing", location="Riyadh")
p2 = Publisher.objects.create(name="Knowledge House", location="Jeddah")
p3 = Publisher.objects.create(name="Future Books", location="Dammam")

a1 = Author.objects.create(name="Ahmed Ali", DOB=date(1980, 5, 12))
a2 = Author.objects.create(name="Sara Mohammed", DOB=date(1985, 8, 20))
a3 = Author.objects.create(name="Omar Hassan", DOB=date(1975, 3, 10))
a4 = Author.objects.create(name="Nora Khalid", DOB=date(1990, 11, 5))
a5 = Author.objects.create(name="Lina Abdullah", DOB=date(1988, 1, 25))

books = [
    ("Python Basics", 45, 7, 2020, 1, p1, [a1, a2]),
    ("Advanced Django", 85, 40, 2022, 5, p1, [a2, a3]),
    ("Database Systems", 70, 25, 2019, 4, p1, [a1]),
    ("Web Development", 60, 50, 2021, 5, p1, [a3, a4]),
    ("Artificial Intelligence", 120, 30, 2018, 5, p2, [a1, a5]),
    ("Data Science", 95, 20, 2023, 4, p2, [a2, a5]),
    ("Computer Networks", 55, 45, 2017, 3, p2, [a3]),
    ("Software Engineering", 75, 15, 2024, 5, p2, [a4, a5]),
    ("Machine Learning", 110, 40, 2016, 5, p3, [a1, a3]),
    ("Cyber Security", 90, 73, 2025, 4, p3, [a2, a4]),
    ("Cloud Computing", 65, 2, 2015, 2, p3, [a3, a5]),
    ("Mobile Applications", 80, 3, 2026, 5, p3, [a4]),
]

for title, price, quantity, year, rating, publisher, authors in books:
    book = Book.objects.create(
        title=title,
        price=price,
        quantity=quantity,
        pubdate=timezone.make_aware(datetime(year, 1, 15, 12, 0)),
        rating=rating,
        publisher=publisher
    )
    book.authors.set(authors)

print("Publishers:", Publisher.objects.count())
print("Authors:", Author.objects.count())
print("Books:", Book.objects.count())
print("Total stock:", sum(Book.objects.values_list("quantity", flat=True)))
