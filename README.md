# 📊 MVT SalesApp: Premium Django Sales Dashboard & CRUD

A modern, full-stack **Django MVT (Model-View-Template)** application featuring a interactive Sales Dashboard, real-time KPI metrics, dynamic Matplotlib data visualizations, and complete CRUD (Create, Read, Update, Delete) management for sales records. 

The interface is styled with a premium, responsive **Bootstrap 5** design system utilizing glassmorphic navigation, modern typography (Plus Jakarta Sans), smooth gradients, and interactive hover effects.

---

## 🌟 Key Features

- **🔒 User Authentication**: Secure login, registration, and logout flows. Authenticated sessions protect all dashboard and CRUD routes.
- **📈 Dynamic Dashboard & Charts**:
  - Live calculations for KPIs: **Total Sales**, **Total Revenue**, **Total Quantity Sold**, and **Average Sale Value**.
  - **Revenue by Product**: Horizontal bar chart visualizing sales distribution.
  - **Sales Share by Category**: Donut chart showing category contributions.
- **📋 Complete Sales CRUD**:
  - Filter records by product name (live query) or category.
  - Form validation on creation and update.
  - Safe confirmation prompt before deleting records.
- **✨ Premium UI/UX Design**: Built-in CSS animations, sleek dark/light contrast patterns, responsive design, and intuitive user feedback via Django's messaging system.

---

## 🚀 Quick Start Guide

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system.

### 2. Install Dependencies
Install Django and Matplotlib using pip:
```bash
pip install django matplotlib
```

### 3. Run migrations & Seed Mock Data
The SQLite database (`db.sqlite3`) is already present and fully migrated. However, you can run migrations or seed/re-seed the database with high-quality mock data if needed:
```bash
# Navigate to project folder
cd crud_basic

# Apply database migrations
python manage.py migrate

# Seed database with mock sales data (clears previous data and seeds 16 realistic sales records)
python manage.py seed_sales
```

### 4. Start the Django Server
Start the local development server:
```bash
python manage.py runserver
```

Open your browser and navigate to:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 🔑 Default Credentials

To save you the setup time, a default superuser account has been pre-configured:

* **Username:** `admin`
* **Password:** `password123`
* **Email:** `admin@example.com`

*Alternatively, you can register a new account instantly from the login page.*

---

## 📂 Project Architecture

```
crud_basic/
│
├── config/               # Project-level configuration
│   ├── settings.py       # Installed apps, DB path, auth redirects
│   ├── urls.py           # Core routing (includes sales.urls)
│   └── ...
│
├── sales/                # Main application app
│   ├── templates/sales/  # HTML templates (base, dashboard, list, forms)
│   ├── management/       # Custom manage.py command to seed data
│   ├── forms.py          # Form definition for Sale CRUD
│   ├── models.py         # Sale model definition with helper property
│   ├── urls.py           # Application-specific routing
│   ├── utils.py          # Headless Matplotlib chart generators
│   └── views.py          # Authentication, Dashboard, and CRUD view controllers
│
└── db.sqlite3            # Pre-populated database file
```

---

## 🧪 Running Tests

The application comes with unit tests covering model properties, redirect logic, and authentication-guarded view access. To run the test suite:
```bash
python manage.py test
```
