Django Intern Assignment – Modular Entity and Mapping API

Project Overview

This project is a backend system built using Django and Django REST
Framework to manage Vendors, Products, Courses, Certifications, and
their relationships.

The system follows a modular architecture where each entity and mapping
is implemented as a separate Django app. All APIs are implemented using
APIView only as required.

Entity hierarchy:

Vendor → Product → Course → Certification

Tech Stack

-   Python
-   Django
-   Django REST Framework
-   drf-yasg (Swagger documentation)

Installed Apps

Django Default Apps

-   django.contrib.admin
-   django.contrib.auth
-   django.contrib.contenttypes
-   django.contrib.sessions
-   django.contrib.messages
-   django.contrib.staticfiles

Third Party Apps

-   rest_framework
-   drf_yasg

Master Apps

-   vendor
-   product
-   course
-   certification

Mapping Apps

-   vendor_product_mapping
-   product_course_mapping
-   course_certification_mapping

Project Structure

django_intern_project │ ├── manage.py ├── requirements.txt ├──
README.txt │ ├── django_intern_project │ ├── settings.py │ ├── urls.py │
├── asgi.py │ └── wsgi.py │ ├── MasterApps │ ├── vendor │ ├── product │
├── course │ └── certification │ ├── MappingApps │ ├──
vendor_product_mapping │ ├── product_course_mapping │ └──
course_certification_mapping

Setup Instructions

1. Clone the repository

git clone cd django_intern_project

2. Create virtual environment

python -m venv venv

3. Activate virtual environment

Windows:

venv

Mac/Linux:

source venv/bin/activate

4. Install dependencies

pip install -r requirements.txt

Database Migration Steps

Run the following commands:

python manage.py makemigrations python manage.py migrate

Create Superuser (Optional)

python manage.py createsuperuser

Run Development Server

python manage.py runserver

Server will start at:

http://127.0.0.1:8000

API Documentation

Swagger UI:

http://127.0.0.1:8000/swagger/

ReDoc:

http://127.0.0.1:8000/redoc/

API Endpoints

Vendor APIs

GET /api/vendors/ → List vendors
POST /api/vendors/ → Create vendor
GET /api/vendors// → Retrieve vendor
PUT /api/vendors// → Update vendor
PATCH /api/vendors// → Partial update vendor
DELETE /api/vendors// → Delete vendor

Product APIs

GET /api/products/
POST /api/products/
GET /api/products//
PUT /api/products//
PATCH /api/products//
DELETE /api/products//

Course APIs

GET /api/courses/
POST /api/courses/
GET /api/courses//
PUT /api/courses//
PATCH /api/courses//
DELETE /api/courses//

Certification APIs

GET /api/certifications/
POST /api/certifications/
GET /api/certifications//
PUT /api/certifications//
PATCH /api/certifications//
DELETE /api/certifications//

Vendor Product Mapping APIs

GET /api/vendor-product-mappings/
POST /api/vendor-product-mappings/
GET /api/vendor-product-mappings//
PUT /api/vendor-product-mappings//
PATCH /api/vendor-product-mappings//
DELETE /api/vendor-product-mappings//

Product Course Mapping APIs

GET /api/product-course-mappings/
POST /api/product-course-mappings/
GET /api/product-course-mappings//
PUT /api/product-course-mappings//
PATCH /api/product-course-mappings//
DELETE /api/product-course-mappings//

Course Certification Mapping APIs

GET /api/course-certification-mappings/
POST /api/course-certification-mappings/
GET /api/course-certification-mappings//
PUT /api/course-certification-mappings//
PATCH /api/course-certification-mappings//
DELETE /api/course-certification-mappings//

Query Parameter Filtering

Examples:

/api/products/?vendor_id=1

/api/courses/?product_id=2

/api/certifications/?course_id=3

Validations Implemented

-   Required field validation
-   Unique code validation for master entities
-   Duplicate mapping prevention
-   Foreign key validation
-   Only one primary mapping allowed per parent

Testing APIs

APIs can be tested using:

-   Postman
-   Swagger UI

Optional Enhancements Implemented

-   Modular Django apps
-   APIView based API design
-   Swagger API documentation
-   Clean project structure

Author

Django Intern Assignment Submission
