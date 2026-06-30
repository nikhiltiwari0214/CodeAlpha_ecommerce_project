# ShopEasy — Simple E-commerce Store

A basic full-stack e-commerce web application built with Django, featuring product listings, a shopping cart, order processing, and user authentication.

## Features

- **Product listings** with category filtering
- **Product detail page** for each item
- **Shopping cart** — add, view, and remove items
- **Order processing** — checkout flow that converts a cart into an order
- **User registration & login** using Django's built-in auth system
- **Order history** — users can view their past orders
- **Admin panel** — manage products, categories, and orders from `/admin`
- **Database** — SQLite, storing products, categories, users, orders, and order items

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django (Python) |
| Frontend | HTML, CSS, Django Templates |
| Database | SQLite |
| Image handling | Pillow |

## Project Structure

```
ecommerce_project/
├── ecommerce/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/                  # Main app
│   ├── models.py           # Product, Category, Order, OrderItem
│   ├── views.py            # All view logic
│   ├── urls.py
│   ├── admin.py
│   └── templates/store/    # HTML templates
├── media/                  # Uploaded product images
├── manage.py
└── db.sqlite3
```

## Database Models

- **Category** — product categories (e.g. Electronics, Clothing)
- **Product** — name, description, price, stock, image, category
- **Order** — linked to a user, has a status (pending/processing/shipped/delivered)
- **OrderItem** — links products to orders with quantity and price

## Setup Instructions

1. **Clone/navigate to the project folder**
   ```bash
   cd ecommerce_project
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install django pillow
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create an admin account**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open in browser**
   - Store: http://127.0.0.1:8000
   - Admin panel: http://127.0.0.1:8000/admin

## How to Use

1. Log in to `/admin` and add a few **Categories** and **Products**.
2. Visit the homepage to browse products.
3. Register a new customer account (or log in).
4. Add products to your cart, then proceed to checkout.
5. View your order history under "My Orders".

## Key URLs

| URL | Description |
|---|---|
| `/` | Homepage / product listing |
| `/product/<id>/` | Product detail page |
| `/cart/` | View shopping cart |
| `/checkout/` | Place an order |
| `/orders/` | Order history |
| `/register/` `/login/` `/logout/` | Authentication |
| `/admin/` | Admin dashboard |

## Notes

- This is a development build using Django's built-in development server — not suitable for production as-is.
- Currency is displayed in ₹ (INR) by default; this can be changed in the templates.
