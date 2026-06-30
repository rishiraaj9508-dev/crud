from django.db import models

class Sale(models.Model):
    CATEGORY_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Clothing', 'Clothing'),
        ('Home & Kitchen', 'Home & Kitchen'),
        ('Books', 'Books'),
        ('Toys', 'Toys'),
        ('Other', 'Other'),
    ]

    product_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Other')

    @property
    def total_revenue(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.product_name} ({self.quantity} x ${self.price:.2f})"
