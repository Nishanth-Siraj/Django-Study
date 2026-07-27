from django.db import models

# Create your models here.
from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class AuthorProfile(models.Model):
    # 1:1 — each author has exactly one profile
    author = models.OneToOneField(
        Author, on_delete=models.CASCADE, related_name="profile"
    )
    bio = models.TextField(blank=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return f"Profile of {self.author.name}"


class Genre(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    # M:1 (i.e. 1:M from Author's side) — one author has many books
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, related_name="books"
    )
    # M:M — a book can have many genres, a genre can have many books
    genres = models.ManyToManyField(Genre, related_name="books", blank=True)
    title = models.CharField(max_length=200)
    published_year = models.PositiveIntegerField()

    def __str__(self):
        return self.title