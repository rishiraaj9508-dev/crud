from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from sales.models import Sale
from datetime import date

class SaleModelTest(TestCase):
    def setUp(self):
        self.sale = Sale.objects.create(
            product_name="Test Product",
            category="Electronics",
            quantity=5,
            price=20.00,
            date=date.today()
        )

    def test_total_revenue_property(self):
        # 5 * 20.00 = 100.00
        self.assertEqual(self.sale.total_revenue, 100.00)

    def test_str_representation(self):
        self.assertEqual(str(self.sale), "Test Product (5 x $20.00)")


class SalesViewsTest(TestCase):
    def setUp(self):
        self.username = "testuser"
        self.password = "password123"
        self.user = User.objects.create_user(username=self.username, password=self.password)
        
        self.sale = Sale.objects.create(
            product_name="Laptop",
            category="Electronics",
            quantity=2,
            price=500.00,
            date=date.today()
        )

    def test_dashboard_redirect_if_not_logged_in(self):
        response = self.client.get(reverse('dashboard'))
        # Should redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_dashboard_access_when_logged_in(self):
        self.client.login(username=self.username, password=self.password)
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'sales/dashboard.html')
        self.assertContains(response, "Sales Dashboard")
        # Should contain total revenue 2 * 500.00 = 1000.00
        self.assertContains(response, "1000.00")

    def test_sale_list_access_when_logged_in(self):
        self.client.login(username=self.username, password=self.password)
        response = self.client.get(reverse('sale_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'sales/sale_list.html')
        self.assertContains(response, "Laptop")

    def test_sale_create_view(self):
        self.client.login(username=self.username, password=self.password)
        response = self.client.post(reverse('sale_create'), data={
            'product_name': 'New Tablet',
            'category': 'Electronics',
            'quantity': 10,
            'price': 150.00,
            'date': date.today().strftime('%Y-%m-%d')
        })
        self.assertEqual(response.status_code, 302) # redirect to sale_list
        self.assertEqual(Sale.objects.filter(product_name='New Tablet').count(), 1)
