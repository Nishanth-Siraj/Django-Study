from app.models import *

# prefetch_related , select_related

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

# Prefetch
from django.db.models import Q,Prefetch
from app.models import *
genres = Genre.objects.prefetch_related(Prefetch("books",queryset=Book.objects.filter(Q(title__icontains="his")|Q(title__icontains="her")),to_attr="genre_data"))

for genre in genres:
     for data in genre.genre_data:
             print(data.title)

# annotate
from django.db.models import Count
from app.models import Genre, Book
genres = Genre.objects.annotate(book_count=Count('books'))
for genre in genres:
    if genre.book_count > 3:
            print(genre.book_count)

