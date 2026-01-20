from django.db import models

# Create your models here.
class Movies(models.Model):

    title = models.CharField(max_length=200, unique=True)

    year = models.PositiveIntegerField()

    GENRE_CHOICES = (("action","action"),
                     ("comedy","comedy"),
                     ("sci-fi","sci-fi"),
                     ("drama","drama"))
    genre = models.CharField(max_length=200,choices=GENRE_CHOICES ,default="drama")

    LANG_CHOICES = (("english","english"),
                    ("japanese","japanese"),
                    ("french","french"),
                    ("malayalam","malayalam"),
                    ("hindi","hindi"))
    
    language = models.CharField(max_length=200, choices=LANG_CHOICES, default="english")

    runtime = models.FloatField()

    def __str__(self):

        return self.name
    