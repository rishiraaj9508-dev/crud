from django.core.management.base import BaseCommand
from sales.models import Sale
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Seeds the database with high-quality mock sales records'

    def handle(self, *args, **kwargs):
        self.stdout.write('Clearing existing sales records...')
        Sale.objects.all().delete()

        # Mock data definitions
        mock_sales = [
            # Electronics
            {"product_name": "MacBook Air M2", "category": "Electronics", "quantity": 3, "price": 999.00, "days_ago": 15},
            {"product_name": "iPhone 15 Pro", "category": "Electronics", "quantity": 5, "price": 899.99, "days_ago": 12},
            {"product_name": "Noise Cancelling Headphones", "category": "Electronics", "quantity": 12, "price": 199.99, "days_ago": 10},
            {"product_name": "Mechanical Keyboard", "category": "Electronics", "quantity": 8, "price": 120.00, "days_ago": 8},
            
            # Clothing
            {"product_name": "Denim Jacket", "category": "Clothing", "quantity": 15, "price": 79.50, "days_ago": 14},
            {"product_name": "Running Shoes", "category": "Clothing", "quantity": 22, "price": 110.00, "days_ago": 11},
            {"product_name": "Woolen Sweater", "category": "Clothing", "quantity": 10, "price": 55.00, "days_ago": 9},
            
            # Home & Kitchen
            {"product_name": "Espresso Coffee Machine", "category": "Home & Kitchen", "quantity": 4, "price": 249.99, "days_ago": 13},
            {"product_name": "Air Fryer XL", "category": "Home & Kitchen", "quantity": 9, "price": 89.99, "days_ago": 7},
            {"product_name": "Stainless Steel Cookware", "category": "Home & Kitchen", "quantity": 6, "price": 150.00, "days_ago": 4},
            
            # Books
            {"product_name": "Django for Beginners", "category": "Books", "quantity": 30, "price": 39.99, "days_ago": 6},
            {"product_name": "Atomic Habits Book", "category": "Books", "quantity": 50, "price": 16.50, "days_ago": 5},
            
            # Toys
            {"product_name": "Lego Castle Set", "category": "Toys", "quantity": 7, "price": 119.99, "days_ago": 3},
            {"product_name": "Remote Control Car", "category": "Toys", "quantity": 14, "price": 45.00, "days_ago": 2},
            
            # Other
            {"product_name": "Yoga Mat Premium", "category": "Other", "quantity": 25, "price": 29.99, "days_ago": 2},
            {"product_name": "Hydro Flask Bottle", "category": "Other", "quantity": 40, "price": 34.99, "days_ago": 1},
        ]

        today = datetime.now().date()
        
        self.stdout.write('Creating new mock sales records...')
        created_count = 0
        for item in mock_sales:
            sale_date = today - timedelta(days=item['days_ago'])
            Sale.objects.create(
                product_name=item['product_name'],
                category=item['category'],
                quantity=item['quantity'],
                price=item['price'],
                date=sale_date
            )
            created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {created_count} sales records!'))
