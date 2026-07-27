import random

from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker

from app.models import Author, AuthorProfile, Book, Genre

fake = Faker()


class Command(BaseCommand):
    help = "Populate Author, AuthorProfile, Genre and Book with 100 records each"

    def add_arguments(self, parser):
        parser.add_argument(
            "--flush",
            action="store_true",
            help="Delete existing data before populating",
        )
        parser.add_argument(
            "--count",
            type=int,
            default=100,
            help="Number of records to create per model (default: 100)",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        count = options["count"]

        if options["flush"]:
            Book.objects.all().delete()
            Genre.objects.all().delete()
            AuthorProfile.objects.all().delete()
            Author.objects.all().delete()
            self.stdout.write(self.style.WARNING("Flushed existing data"))

        # ---- Genres (100) ----
        genres = []
        seen_genre_names = set()
        while len(genres) < count:
            name = fake.unique.word().capitalize()
            if name in seen_genre_names:
                continue
            seen_genre_names.add(name)
            genre, _ = Genre.objects.get_or_create(name=name)
            genres.append(genre)
        self.stdout.write(self.style.SUCCESS(f"Created {len(genres)} genres"))

        # ---- Authors + Profiles (100 each, 1:1) ----
        authors = []
        for _ in range(count):
            author = Author.objects.create(
                name=fake.name(),
                email=fake.unique.email(),
            )
            AuthorProfile.objects.create(
                author=author,
                bio=fake.paragraph(nb_sentences=3),
                website=fake.url(),
            )
            authors.append(author)
        self.stdout.write(
            self.style.SUCCESS(f"Created {len(authors)} authors with profiles")
        )

        # ---- Books (100, FK to Author + M:M to Genre) ----
        books = []
        for _ in range(count):
            book = Book.objects.create(
                title=fake.sentence(nb_words=4).rstrip("."),
                author=random.choice(authors),
                published_year=fake.year(),
            )
            # attach 1-3 random genres to each book
            book.genres.set(random.sample(genres, k=random.randint(1, 3)))
            books.append(book)
        self.stdout.write(self.style.SUCCESS(f"Created {len(books)} books"))

        self.stdout.write(
            self.style.SUCCESS(
                f"Done. Authors: {Author.objects.count()}, "
                f"Profiles: {AuthorProfile.objects.count()}, "
                f"Genres: {Genre.objects.count()}, "
                f"Books: {Book.objects.count()}"
            )
        )