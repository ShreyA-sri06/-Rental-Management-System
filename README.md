# RentEase

RentEase is a rental property platform built using Django. The project helps users search, explore, and manage rental properties such as flats, houses, and PG accommodations.

## Features

* User authentication and login system
* Property listing and management
* Property detail pages
* Search properties by location, title, and description
* Add property functionality for owners
* Property availability system
* JSON API for frontend integration
* Responsive frontend UI

---

# Tech Stack

## Backend

* Python
* Django
* SQLite

## Frontend

* HTML
* CSS
* JavaScript
* Bootstrap

## Additional Features

* Smart property filtering
* Search functionality
* Responsive user experience

---

# Project Structure

```bash
rental_project/
│
├── properties/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── users/
├── manage.py
├── db.sqlite3
└── requirements.txt
```

---

# Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/your-username/rentease.git
cd rentease
```

## 2. Create Virtual Environment

```bash
python -m venv venv
```

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# Create Superuser

```bash
python manage.py createsuperuser
```

---

# Run Development Server

```bash
python manage.py runserver
```

Open browser:

```text
http://127.0.0.1:8000/
```

---

# API Example

## Property Search API

```text
/api/search/?search=Kanpur
```

Returns JSON data for frontend integration.

---

# Future Improvements

* Advanced property filtering
* Property recommendation system
* Google Maps integration
* Online rent payment
* Image-based property search
* Cloud database integration
* Property review and rating system

---

# Author

Shreya Srivastava

---

# License

This project is developed for educational and portfolio purposes.
