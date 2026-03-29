from demoapp.models import Author, Book

a1 = Author.objects.get(authorName="George Orwell")
b1 = Book.objects.create(bookName="1984", author=a1, price=1365, pubYear=1949)

a2 = Author.objects.get(authorName="Paulo Coelho")
b2 = Book.objects.create(bookName="The Alchemist", author=a2, price=1640, pubYear=1988)

a3 = Author.objects.get(authorName="Dan Brown")
b3 = Book.objects.create(bookName="The Da Vinci Code", author=a3, price=1580, pubYear=2003)

a4 = Author.objects.get(authorName="Jane Austen")
b4 = Book.objects.create(bookName="Pride and Prejudice", author=a4, price=1240, pubYear=1813)

# Book.objects.all().delete()