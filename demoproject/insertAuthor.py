from demoapp.models import Author

a1 = Author.objects.create(authorName="George Orwell", country = "United Kingdom")
a2 = Author.objects.create(authorName="Paulo Coelho", country="Brazil")
a3 = Author.objects.create(authorName="Dan Brown", country="United States")
a4 = Author.objects.create(authorName="Jane Austen",country="United Kingdom")