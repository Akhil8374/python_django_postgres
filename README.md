# Professional Backend Communication: Django REST Framework

This project demonstrates the core concepts of professional backend engineering using Django REST Framework (DRF) and PostgreSQL. It serves as a foundational template for understanding REST APIs, the HTTP protocol, JSON data handling, API design standards, and testing.

## Key Technical Pillars

### 1. REST APIs (Representational State Transfer)
REST is an architectural style for designing networked applications. It relies on a stateless, client-server, cacheable communications protocol — virtually always HTTP. 
In our `employees` application, we expose a REST API that represents "Employee" resources. 

### 2. HTTP Protocol & Methods
Our API utilizes standard HTTP methods to perform CRUD (Create, Read, Update, Delete) operations on resources:
- **GET**: Retrieve data (e.g., `GET /api/employees/` to list all, `GET /api/employees/{id}/` to get one).
- **POST**: Create a new resource (e.g., `POST /api/employees/` with JSON payload).
- **PUT**: Update an existing resource completely.
- **PATCH**: Partially update an existing resource.
- **DELETE**: Remove a resource.

> [!NOTE]
> HTTP Status Codes are equally important. Our API returns standard codes like `200 OK`, `201 Created`, `400 Bad Request`, and `404 Not Found` to communicate the outcome of the request effectively.

### 3. JSON Data Handling
JSON (JavaScript Object Notation) is the standard format for exchanging data in modern web APIs. 
In DRF, **Serializers** are responsible for translating complex data types (like Django models) into Python native datatypes that can then be easily rendered into JSON. They also handle deserialization, validating parsed data back into complex types.
- Check `employees/serializers.py` to see how the `EmployeeSerializer` automatically maps the `Employee` model to JSON.

### 4. API Design Standards
- **Resource-based URLs**: We use plural nouns for endpoints (`/api/employees/` instead of `/api/getEmployee`).
- **DRF Routers**: We utilize `DefaultRouter` in `employees/urls.py` to automatically generate standard RESTful URL routes for our `ViewSet`.
- **Pagination & Filtering**: DRF `ModelViewSets` provide built-in hooks to implement standard API features easily.

### 5. Professional Testing
Automated testing is crucial for professional backend development. 
- In `employees/tests.py`, we use DRF's `APITestCase`.
- We test that endpoints respond with the correct HTTP status codes.
- We verify that the JSON data returned matches expectations and that database state changes occur properly.

## Getting Started

### Prerequisites
- Python 3.10+
- PostgreSQL server running locally.

### Setup Instructions

1. **Database Setup**: 
   Create a PostgreSQL database named `drf_training_db` and ensure your user has access.
   ```sql
   CREATE DATABASE drf_training_db;
   ```

2. **Environment Variables**:
   Check the `.env` file in the root directory and update your PostgreSQL credentials if they differ from the defaults (user: `postgres`, password: `postgres`).

3. **Virtual Environment**:
   Activate the virtual environment.
   ```bash
   .\venv\Scripts\activate
   ```

4. **Run Migrations**:
   Generate and apply the database tables for the project.
   ```bash
   python manage.py makemigrations employees
   python manage.py migrate
   ```

5. **Run Tests**:
   Execute the test suite to ensure everything is wired up correctly.
   ```bash
   python manage.py test
   ```

6. **Start the Development Server**:
   ```bash
   python manage.py runserver
   ```
   Navigate to `http://localhost:8000/api/employees/` in your browser to interact with the Browsable API provided by DRF.
