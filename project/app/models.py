from django.db import models

class Book(models.Model):
    name = models.CharField()
    pages = models.IntegerField()
    price = models.IntegerField()

    def __str__(self):
        return self.name

class Author(models.Model):
    name = models.CharField()
    surname = models.CharField()
    book = models.ForeignKey(Book,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Publisher(models.Model):
    name = models.CharField()
    surname = models.CharField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return self.name