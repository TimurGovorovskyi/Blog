from django.db import models
from django.utils import timezone

class Author(models.Model):
    name = models.CharField(max_length=50)
    bio = models.TextField()

    def __str__(self):
        return f"Користувач {self.name}. Подробиці користувача: {self.bio}"

class Post(models.Model):
    title = models.CharField(max_length=50)
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)
    content = models.TextField()
    published_date = models.DateTimeField()

    def __str__(self):
        return f"Пост {self.title} ({self.published_date}), опублікований користувачем {self.author.name}"

    def published_recently(self):
        now = timezone.now()
        return (now - self.published_date).days < 7