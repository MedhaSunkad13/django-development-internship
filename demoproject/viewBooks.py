from demoapp.models import Book

rows = Book.objects.select_related()
print("\n List of Books: ")
print("-" * 110)

for r in rows:
    print(f"BookName: {r.bookName:<20} AuthorName: {r.author.authorName:<20} Price: {r.price:<20} Publish_Year: {r.pubYear:<20}")