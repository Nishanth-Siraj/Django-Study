from app.models import *

authors = Author.objects.select_related('profile')
for author in authors:
    print(author.profile.website)

author_profile = AuthorProfile.objects.select_related('author')
for author_p in author_profile:
    print(author_p.author.name)

authors = Author.objects.prefetch_related('books')
for author in authors:
    for book in author.books.all():
            print(book.published_year)

books  = Book.objects.prefetch_related('genres')
for book in books:
     for genre in book.genres.all():
             print(f"{genre.name}")