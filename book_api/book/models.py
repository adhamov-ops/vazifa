from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)



class Book(models.Model):
    title = models.CharField(max_length=200)
    pages = models.PositiveIntegerField()
    author = models.CharField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Comment(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

