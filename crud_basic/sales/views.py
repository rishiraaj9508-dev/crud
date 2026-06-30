from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib import messages
from django.db.models import Sum

from .models import Sale
from .forms import SaleForm
from .utils import generate_sales_by_product_chart, generate_category_share_chart

# --- Authentication Views ---

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, f"Account created successfully. Welcome, {user.username}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")
    else:
        form = UserCreationForm()
    return render(request, 'sales/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                auth_login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('dashboard')
        messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'sales/login.html', {'form': form})

def logout_view(request):
    auth_logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


# --- Dashboard View ---

@login_required
def dashboard_view(request):
    sales = Sale.objects.all().order_by('-date')
    
    # Calculate KPIs
    total_sales = sales.count()
    total_revenue = sum(sale.total_revenue for sale in sales)
    total_qty = sum(sale.quantity for sale in sales)
    avg_sale_value = total_revenue / total_sales if total_sales > 0 else 0
    
    # Generate Charts
    product_chart = generate_sales_by_product_chart(sales)
    category_chart = generate_category_share_chart(sales)
    
    context = {
        'total_sales': total_sales,
        'total_revenue': total_revenue,
        'total_qty': total_qty,
        'avg_sale_value': avg_sale_value,
        'product_chart': product_chart,
        'category_chart': category_chart,
    }
    return render(request, 'sales/dashboard.html', context)


# --- CRUD Views ---

@login_required
def sale_list(request):
    query = request.GET.get('q', '')
    category_filter = request.GET.get('category', '')
    
    sales = Sale.objects.all().order_by('-date')
    
    if query:
        sales = sales.filter(product_name__icontains=query)
    if category_filter:
        sales = sales.filter(category=category_filter)
        
    categories = [choice[0] for choice in Sale.CATEGORY_CHOICES]
    
    context = {
        'sales': sales,
        'query': query,
        'category_filter': category_filter,
        'categories': categories,
    }
    return render(request, 'sales/sale_list.html', context)

@login_required
def sale_create(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Sale record created successfully!")
            return redirect('sale_list')
    else:
        form = SaleForm()
    return render(request, 'sales/sale_form.html', {'form': form, 'title': 'Create Sale Record'})

@login_required
def sale_update(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if request.method == 'POST':
        form = SaleForm(request.POST, instance=sale)
        if form.is_valid():
            form.save()
            messages.success(request, "Sale record updated successfully!")
            return redirect('sale_list')
    else:
        form = SaleForm(instance=sale)
    return render(request, 'sales/sale_form.html', {'form': form, 'title': 'Update Sale Record'})

@login_required
def sale_delete(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if request.method == 'POST':
        sale.delete()
        messages.success(request, "Sale record deleted successfully!")
        return redirect('sale_list')
    return render(request, 'sales/sale_confirm_delete.html', {'sale': sale})
