from apps.bookmodule.models import Book, Address, Student

books = [
    ("Quantum Computing", "Alice Smith", 75, 4),
    ("Data Science", "Quinn Brown", 120, 5),
    ("Python Basics", "John Smith", 60, 2),
    ("Web Development", "Mary Jones", 90, 3),
    ("Database Systems", "Kevin Lee", 110, 4),
]

for title, author, price, edition in books:
    Book.objects.update_or_create(
        title=title,
        defaults={"author": author, "price": price, "edition": edition}
    )

riyadh, _ = Address.objects.get_or_create(city="Riyadh")
buraydah, _ = Address.objects.get_or_create(city="Buraydah")
unaizah, _ = Address.objects.get_or_create(city="Unaizah")

students = [
    ("Sara", 21, riyadh),
    ("Noura", 22, riyadh),
    ("Maha", 20, buraydah),
    ("Reem", 23, buraydah),
    ("Huda", 21, unaizah),
]

for name, age, address in students:
    Student.objects.update_or_create(
        name=name,
        defaults={"age": age, "address": address}
    )

print("Lab 8 sample data inserted successfully.")
print("Books:", Book.objects.count())
print("Students:", Student.objects.count())
print("Addresses:", Address.objects.count())
