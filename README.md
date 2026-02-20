# 🛍 Django eCommerce Application

This project supports:

- Buyers and Vendors (role-based access)
- Vendor store & product management
- Product browsing with search and pagination
- Shopping cart & checkout system
- Order history (My Orders)
- Product reviews with verified purchase flag
- Store average rating calculation
- Vendor dashboard statistics
- Password reset with expiring tokens
- RESTful API (Django REST Framework)
- Unit testing

---

# 🚀 Features

## 👤 Authentication & Roles
- User registration and login
- Role selection (Buyer or Vendor)
- Role-based permissions using decorators
- Password reset with secure token expiration
- Token authentication for REST API

---

## 🛒 Buyer Features
- Browse all stores
- View products in a store
- 🔍 Search products within a store
- 📄 Paginated product listings
- Add products to cart
- Checkout and generate order
- 🧾 View order history ("My Orders")
- Leave product reviews
- Verified purchase flag on reviews

---

## 🏪 Vendor Features
- Vendor dashboard
- Create / edit / delete stores
- Create / edit / delete products
- 📊 Vendor statistics:
  - Total stores
  - Total products

---

## ⭐ Store Enhancements
- Store average rating calculation
- Displays rating with 1 decimal precision
- Handles “No ratings yet” case

---

## ✉ Email
- Checkout invoice email (console backend in development)
- Password reset email (console backend)

---

# 🔌 REST API (Django REST Framework)

This project extends the eCommerce system with a RESTful API so vendors and buyers can interact with resources programmatically.

### Authentication
- Token-based authentication (`/api/auth/token/`)
- Session authentication supported
- Protected endpoints require login

---

## API Features Implemented

### Vendor Actions (Authenticated Vendor Only)
- Create new stores
- Add products to their own stores
- Retrieve reviews for products belonging to their stores

### Buyer + Vendor Actions (Authenticated)
- Retrieve list of vendors
- Retrieve stores under each vendor
- Retrieve products belonging to a store

---

## API Endpoints

### Authentication
```
POST /api/auth/token/
```

### Vendors
```
GET /api/vendors/
GET /api/vendors/<vendor_id>/stores/
```

### Stores
```
GET  /api/stores/
POST /api/stores/        (vendor only)
```

### Products
```
GET  /api/stores/<store_id>/products/
POST /api/stores/<store_id>/products/  (vendor + ownership required)
```

### Reviews
```
GET /api/products/<product_id>/reviews/  (vendor ownership required)
```

---

## API Security & Permissions

Custom permission classes were implemented:

- **IsVendor**
  - Ensures user has vendor role

- **IsStoreOwner**
  - Vendors can only add products to their own stores

- **IsProductStoreOwner**
  - Vendors can only retrieve reviews for products in their stores

---

# 🧩 What I Implemented (Task Summary)

For this task, I extended the existing eCommerce application by adding a RESTful API using Django REST Framework.

The implementation includes:

- Installing and configuring Django REST Framework
- Adding token authentication
- Creating serializers to convert models into JSON responses
- Creating API views using generic views
- Creating custom permission classes for role and ownership validation
- Implementing endpoints for:
  - Vendor store creation
  - Product creation under vendor stores
  - Vendor review retrieval
  - Vendor and buyer resource retrieval
- Connecting API routes to the main project URLs
- Testing endpoints using token authentication

The API follows REST principles by using appropriate HTTP methods, authentication checks, and resource-based endpoints.

---

# 🏗 Architecture Overview

Views are separated by responsibility:

- `views_public_*` → Public browsing
- `views_vendor_*` → Vendor dashboard
- `views_cart.py` → Cart & checkout
- `views_orders.py` → Buyer order history
- `views_password_reset.py` → Password reset system
- `shop/api/` → REST API (serializers, views, permissions, urls)

Cart is session-based.

Orders store **product snapshots** to ensure historical accuracy even if products are edited later.

---

# 📁 Project Structure

```text
ecommerce_project/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── ecommerce_project/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
└── shop/
    ├── models.py
    ├── views_auth.py
    ├── views_public_products.py
    ├── views_public_stores.py
    ├── views_vendor_products.py
    ├── views_vendor_stores.py
    ├── views_cart.py
    ├── views_orders.py
    ├── views_password_reset.py
    ├── forms.py
    ├── permissions.py
    ├── tests.py
    │
    ├── api/
    │   ├── serializers.py
    │   ├── permissions.py
    │   ├── views.py
    │   └── urls.py
    │
    ├── static/
    └── templates/
```

---

# ⚙ Installation

## 1️⃣ Create virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```

## 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

## 3️⃣ Run migrations

```bash
python manage.py migrate
```

## 4️⃣ Run server

```bash
python manage.py runserver
```

---

# 🧪 Testing the API (Example)

Get authentication token:

```bash
POST /api/auth/token/
```

Use token:

```
Authorization: Token <your_token>
```

---

# 🧠 Result

This project demonstrates:

- Django MVC architecture
- Role-based access control
- Secure API design with authentication
- RESTful resource modelling
- Real-world eCommerce workflow
