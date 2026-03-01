# 🛍 Django eCommerce Application

A Django-based eCommerce capstone project featuring role-based access for buyers and vendors, store and product management, cart and checkout, product reviews, REST API support, Sphinx documentation, and Docker setup.

## 🚀 Features

### 👤 Authentication & Roles

* User registration and login
* Role selection (**Buyer** or **Vendor**)
* Role-based permissions using decorators
* Password reset with secure token expiration
* Token authentication for REST API

### 🛒 Buyer Features

* Browse all stores
* View products in a store
* Search products within a store
* Paginated product listings
* Add products to cart
* Checkout and generate an order
* View order history (**My Orders**)
* Leave product reviews
* Verified purchase flag on reviews

### 🏪 Vendor Features

* Vendor dashboard
* Create, edit, and delete stores
* Create, edit, and delete products
* Vendor statistics:

  * Total stores
  * Total products

### ⭐ Store Enhancements

* Store average rating calculation
* Rating display with 1 decimal precision
* Handles the **“No ratings yet”** case

### ✉️ Email

* Checkout invoice email (**console backend in development**)
* Password reset email (**console backend**)

---

## 🔌 REST API (Django REST Framework)

This project extends the eCommerce system with a RESTful API so vendors and buyers can interact with resources programmatically.

### Authentication

* Token-based authentication: `/api/auth/token/`
* Session authentication supported
* Protected endpoints require login

### API Features Implemented

#### Vendor Actions (Authenticated Vendor Only)

* Create new stores
* Add products to their own stores
* Retrieve reviews for products belonging to their stores

#### Buyer + Vendor Actions (Authenticated)

* Retrieve list of vendors
* Retrieve stores under each vendor
* Retrieve products belonging to a store

### API Endpoints

#### Authentication

```text
POST /api/auth/token/
```

#### Vendors

```text
GET /api/vendors/
GET /api/vendors/<vendor_id>/stores/
```

#### Stores

```text
GET  /api/stores/
POST /api/stores/        (vendor only)
```

#### Products

```text
GET  /api/stores/<store_id>/products/
POST /api/stores/<store_id>/products/  (vendor + ownership required)
```

#### Reviews

```text
GET /api/products/<product_id>/reviews/  (vendor ownership required)
```

### API Security & Permissions

Custom permission classes were implemented:

* **IsVendor**
  Ensures the user has the vendor role.

* **IsStoreOwner**
  Vendors can only add products to their own stores.

* **IsProductStoreOwner**
  Vendors can only retrieve reviews for products in their own stores.

---

## 🧩 What I Implemented (Task Summary)

For this task, I extended the existing eCommerce application by adding a RESTful API using Django REST Framework.

The implementation includes:

* Installing and configuring Django REST Framework
* Adding token authentication
* Creating serializers to convert models into JSON responses
* Creating API views using generic views
* Creating custom permission classes for role and ownership validation
* Implementing endpoints for:

  * Vendor store creation
  * Product creation under vendor stores
  * Vendor review retrieval
  * Vendor and buyer resource retrieval
* Connecting API routes to the main project URLs
* Testing endpoints using token authentication

The API follows REST principles by using appropriate HTTP methods, authentication checks, and resource-based endpoints.

---

## 🏗 Architecture Overview

Views are separated by responsibility:

* `views_public_*` → Public browsing
* `views_vendor_*` → Vendor dashboard
* `views_cart.py` → Cart and checkout
* `views_orders.py` → Buyer order history
* `views_password_reset.py` → Password reset system
* `shop/api/` → REST API (`serializers`, `views`, `permissions`, `urls`)

Additional design notes:

* The cart is session-based
* Orders store **product snapshots** to preserve historical accuracy even if products are edited later

---

## 📁 Project Structure

```text
ecommerce_project_pt2/
│
├── manage.py
├── requirements.txt
├── README.md
├── Dockerfile
├── .dockerignore
├── docs/
│   └── ...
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

## ⚙ Installation (Virtual Environment)

### 1. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run migrations

```bash
python manage.py migrate
```

### 4. Run the development server

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

---

## 🐳 Docker Setup

This project can also be run inside Docker.

### Build the Docker image

```bash
docker build -t ecommerce-project .
```

### Run the Docker container

```bash
docker run -p 8000:8000 ecommerce-project
```

Then open in your browser:

```text
http://localhost:8000/
```

> **Note:** Inside Docker, Django runs on `0.0.0.0:8000`, but on your local machine you should open `http://localhost:8000/`.

---

## 📚 Sphinx Documentation

This project includes user-friendly documentation generated with Sphinx.

### Build the documentation

#### Windows

```powershell
cd docs
.\make.bat html
```

#### macOS / Linux

```bash
cd docs
make html
```

Generated HTML documentation will be available in:

```text
docs/_build/html/
```

Open `index.html` from that folder in your browser to view the documentation.

> **Note:** The generated documentation is intentionally included in this repository so it is easier for reviewers to access.

---

## 🔐 Environment Variables / Secrets

Do not commit real passwords, secret keys, or access tokens to a public repository.

This project supports safer configuration through environment variables, including:

* `DJANGO_SECRET_KEY`
* `DJANGO_DEBUG`
* `DJANGO_ALLOWED_HOSTS`
* `USE_MYSQL`
* `MYSQL_DATABASE`
* `MYSQL_USER`
* `MYSQL_PASSWORD`
* `MYSQL_HOST`
* `MYSQL_PORT`

If these are not provided, the project uses local development defaults where applicable.

---

## 🧪 Testing

Run the test suite with:

```bash
python manage.py test
```

### API authentication example

Get an authentication token:

```text
POST /api/auth/token/
```

Use the token in requests:

```text
Authorization: Token <your_token>
```

---

## ✅ Reviewer Notes

If running the project locally for the first time:

```bash
python manage.py migrate
python manage.py runserver
```

If running the Docker version:

```bash
docker build -t ecommerce-project .
docker run -p 8000:8000 ecommerce-project
```

Then access:

```text
http://localhost:8000/
```

---

## 🧠 Result

This project demonstrates:

* Django MVC architecture
* Role-based access control
* Secure API design with authentication
* RESTful resource modelling
* Real-world eCommerce workflow
* Sphinx documentation
* Docker containerization