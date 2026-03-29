from demoapp.models import Author

rows = Author.objects.all()
print("List of authors and country: ")
print("-" * 50)
for r in rows:
    print(f"AuthorName: {r.authorName:<20} Country: {r.country:<20}")