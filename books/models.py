from django.db import models

# Create your models here.


class Book(models.Model):
    kategorya = [
        ('programming', 'Dasturlash'),
        ('business', 'Biznes'),
        ('psychology', 'Psixologiya'),
        ('fiction', 'Badiiy'),
    ]

    title=models.CharField(max_length=200)
    author=models.CharField(max_length=150)
    category=models.CharField(max_length=50, choices=kategorya)
    price=models.DecimalField(max_digits=8,decimal_places=2)
    pages=models.PositiveIntegerField(default=100)
    in_stock=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} — {self.author}"

