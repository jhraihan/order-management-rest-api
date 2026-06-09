# E-Commerce Order Management REST API

A robust backend REST API built with Django and Django REST Framework (DRF) for an e-commerce platform. It handles user authentication via JWT, product categorization, cart management, and order processing workflows.

## Features

* **JWT Authentication:** Secure login and registration using `rest_framework_simplejwt`.
* **User Profiling:** Custom user profiles extending the default Django User model.
* **Product Catalog:** Manage categories and products with active/inactive status toggles.
* **Cart Management:** Add items to a cart, calculate total amounts dynamically, and track cart status.
* **Order Processing:** Automatic generation of unique order numbers and detailed financial tracking (discounts, VAT, shipping, and grand totals).

## Tech Stack

* **Framework:** Django 6.0.6, Django REST Framework
* **Authentication:** Simple JWT
* **Database:** SQLite3 (Default for development)
