from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return self.title

class Order(models.Model):
    user_name = models.CharField(max_length=100)
    days_count = models.IntegerField()
    date = models.DateField()
    books = models.ManyToManyField(Book)

    def __str__(self):
        return f"Order {self.id}"
