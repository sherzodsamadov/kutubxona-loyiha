from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=150)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    published_year = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Member(models.Model):
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    joined_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name