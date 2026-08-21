from django.db import models

# Create your models here.

class Author(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    ]

    name = models.CharField(max_length=255)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')
    address = models.TextField()
    birth_date = models.DateField()
    join_date = models.DateField(auto_now_add=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Blog(models.Model):
    LANGUAGE_CHOICES = [
        ('AM', 'Amharic'),
        ('EN', 'English')
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, default='EN')
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    date_created = models.DateField(auto_now_add=True)
    read_by = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title