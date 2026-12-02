from .models import Book, Student, Address
from django.db.models import Q, Count, Sum, Avg, Max, Min
from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    name = request.GET.get("name") or "world!"
    return render(request, "bookmodule/index.html", {"name": name})


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def viewbook(request, bookId):
    book1 = {
        'id': 123,
        'title': 'Continuous Delivery',
        'author': 'J. Humble and D. Farley'
    }
    book2 = {
        'id': 456,
        'title': 'Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }
    targetBook = None
    if book1['id'] == bookId:
        targetBook = book1
    if book2['id'] == bookId:
        targetBook = book2
    return render(request, 'bookmodule/show.html', {'book': targetBook})


def one_book(request):
    return render(request, "bookmodule/one_book.html")


def html5_links(request):
    return render(request, "bookmodule/links.html")


def html5_formatting(request):
    return render(request, "bookmodule/formatting.html")


def html5_listing(request):
    return render(request, "bookmodule/listing.html")


def html5_tables(request):
    return render(request, "bookmodule/tables.html")


def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }
    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }
    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }
    return [book1, book2, book3]


def search_books(request):
    if request.method == "POST":
        string = (request.POST.get('keyword') or '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(
            request,
            'bookmodule/bookList.html',
            {'books': newBooks}
        )

    return render(request, 'bookmodule/search.html')


def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def complex_query(request):
    mybooks = Book.objects.filter(
        author__isnull=False
    ).filter(
        title__icontains='and'
    ).filter(
        edition__gte=2
    ).exclude(
        price__lte=100
    )[:10]

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')



def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, "bookmodule/lab8_task1.html", {"books": books})


def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (
            Q(title__icontains="qu") | Q(author__icontains="qu")
        )
    )
    return render(request, "bookmodule/lab8_task2.html", {"books": books})


def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) & (
            ~Q(title__icontains="qu") | ~Q(author__icontains="qu")
        )
    )
    return render(request, "bookmodule/lab8_task3.html", {"books": books})


def lab8_task4(request):
    books = Book.objects.order_by("title")
    return render(request, "bookmodule/lab8_task4.html", {"books": books})


def lab8_task5(request):
    statistics = Book.objects.aggregate(
        total_books=Count("id"),
        total_price=Sum("price"),
        average_price=Avg("price"),
        maximum_price=Max("price"),
        minimum_price=Min("price")
    )
    return render(request, "bookmodule/lab8_task5.html", {"statistics": statistics})


def lab8_task7(request):
    cities = Address.objects.annotate(student_count=Count("students")).order_by("city")
    return render(request, "bookmodule/lab8_task7.html", {"cities": cities})

from django.db.models import OuterRef, Subquery, Prefetch
from .models import Publisher

def lab9_task1(request):
    books = list(Book.objects.all())
    total_stock = sum(book.quantity for book in books)

    for book in books:
        book.availability_percentage = (
            round((book.quantity / total_stock) * 100, 2)
            if total_stock else 0
        )

    return render(request, "bookmodule/lab9_task1.html", {
        "books": books,
        "total_stock": total_stock
    })


def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum("book__quantity")
    ).order_by("name")

    return render(request, "bookmodule/lab9_task2.html", {
        "publishers": publishers
    })


def lab9_task3(request):
    oldest_book = Book.objects.filter(
        publisher=OuterRef("pk")
    ).order_by("pubdate", "id")

    publishers = Publisher.objects.annotate(
        oldest_book_title=Subquery(oldest_book.values("title")[:1]),
        oldest_book_date=Subquery(oldest_book.values("pubdate")[:1])
    ).order_by("name")

    return render(request, "bookmodule/lab9_task3.html", {
        "publishers": publishers
    })


def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        average_price=Avg("book__price"),
        minimum_price=Min("book__price"),
        maximum_price=Max("book__price")
    ).order_by("name")

    return render(request, "bookmodule/lab9_task4.html", {
        "publishers": publishers
    })


def lab9_task5(request):
    highly_rated = Book.objects.filter(rating__gte=4)

    publishers = Publisher.objects.annotate(
        highly_rated_count=Count(
            "book",
            filter=Q(book__rating__gte=4)
        )
    ).prefetch_related(
        Prefetch(
            "book_set",
            queryset=highly_rated,
            to_attr="highly_rated_books"
        )
    ).order_by("name")

    return render(request, "bookmodule/lab9_task5.html", {
        "publishers": publishers
    })


def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        matching_books_count=Count(
            "book",
            filter=Q(
                book__price__gt=50,
                book__quantity__lt=5,
                book__quantity__gte=1
            )
        )
    ).order_by("name")

    return render(request, "bookmodule/lab9_task6.html", {
        "publishers": publishers
    })

from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from .forms import BookForm


def lab10_part1_list(request):
    books = Book.objects.all().order_by("id")
    return render(request, "bookmodule/lab10_part1_list.html", {"books": books})


def lab10_part1_add(request):
    errors = {}
    values = {"title": "", "author": "", "price": "0", "edition": "1"}

    if request.method == "POST":
        values = {key: request.POST.get(key, "").strip() for key in values}
        try:
            title = values["title"]
            author = values["author"]
            price = float(values["price"])
            edition = int(values["edition"])

            if not title:
                errors["title"] = "Title is required."
            if not author:
                errors["author"] = "Author is required."
            if price < 0:
                errors["price"] = "Price cannot be negative."
            if edition < 1:
                errors["edition"] = "Edition must be at least 1."

            if not errors:
                Book.objects.create(
                    title=title,
                    author=author,
                    price=price,
                    edition=edition,
                    pubdate=timezone.now()
                )
                return redirect("lab10_part1_list")

        except (ValueError, TypeError):
            errors["general"] = "Enter a valid price and edition."

    return render(request, "bookmodule/lab10_part1_form.html", {
        "values": values, "errors": errors, "heading": "Add Book",
        "action": "Add Book"
    })


def lab10_part1_edit(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    errors = {}
    values = {
        "title": book.title,
        "author": book.author,
        "price": str(book.price),
        "edition": str(book.edition)
    }

    if request.method == "POST":
        values = {key: request.POST.get(key, "").strip() for key in values}
        try:
            price = float(values["price"])
            edition = int(values["edition"])

            if not values["title"]:
                errors["title"] = "Title is required."
            if not values["author"]:
                errors["author"] = "Author is required."
            if price < 0:
                errors["price"] = "Price cannot be negative."
            if edition < 1:
                errors["edition"] = "Edition must be at least 1."

            if not errors:
                book.title = values["title"]
                book.author = values["author"]
                book.price = price
                book.edition = edition
                book.save()
                return redirect("lab10_part1_list")

        except (ValueError, TypeError):
            errors["general"] = "Enter a valid price and edition."

    return render(request, "bookmodule/lab10_part1_form.html", {
        "values": values, "errors": errors, "heading": "Edit Book",
        "action": "Save Changes"
    })


def lab10_part1_delete(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == "POST":
        book.delete()
    return redirect("lab10_part1_list")


def lab10_part2_list(request):
    books = Book.objects.all().order_by("id")
    return render(request, "bookmodule/lab10_part2_list.html", {"books": books})


def lab10_part2_add(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.pubdate = timezone.now()
            book.save()
            return redirect("lab10_part2_list")
    else:
        form = BookForm()

    return render(request, "bookmodule/lab10_part2_form.html", {
        "form": form, "heading": "Add Book", "action": "Add Book"
    })


def lab10_part2_edit(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("lab10_part2_list")
    else:
        form = BookForm(instance=book)

    return render(request, "bookmodule/lab10_part2_form.html", {
        "form": form, "heading": "Edit Book", "action": "Save Changes"
    })


def lab10_part2_delete(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == "POST":
        book.delete()
    return redirect("lab10_part2_list")
