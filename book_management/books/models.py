from django.db import models

# Create your models here.
class Books(models.Model):
    book_name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    publisher = models.CharField(max_length=100)
    year_of_publication = models.IntegerField()

    def __str__(self):
        return self.book_name

    