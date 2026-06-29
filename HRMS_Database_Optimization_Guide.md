# HRMS Database Optimization Guide

## Table of Contents
1. [Module 1: Enterprise Database Design](#module-1-enterprise-database-design)
2. [Module 2: Database Constraints](#module-2-database-constraints)
3. [Module 3: Indexing](#module-3-indexing)
4. [Module 4: PostgreSQL Query Optimization](#module-4-postgresql-query-optimization)
5. [Module 5: Advanced SQL](#module-5-advanced-sql)
6. [Module 6: Joins](#module-6-joins)
7. [Module 7: Transactions](#module-7-transactions)
8. [Module 8: Django Transactions](#module-8-django-transactions)
9. [Module 9: Raw SQL in Django](#module-9-raw-sql-in-django)
10. [Module 10: Query Optimization in Django ORM](#module-10-query-optimization-in-django-orm)
11. [Module 11: Database Backup & Restore](#module-11-database-backup--restore)
12. [Professional Project Structure](#professional-project-structure)
13. [Git Workflow & Jira Story](#git-workflow--jira-story)
14. [Submission Checklist](#submission-checklist)

---

### Module 1: Enterprise Database Design

**Normalization**
- **First Normal Form (1NF)** – atomic columns, unique rows.
- **Second Normal Form (2NF)** – no partial dependency on a subset of a composite primary key.
- **Third Normal Form (3NF)** – no transitive dependency.

**Example HRMS Schema**
```sql
-- Departments
CREATE TABLE departments (
    id   SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- Employees
CREATE TABLE employees (
    id            SERIAL PRIMARY KEY,
    employee_id   VARCHAR(20) NOT NULL UNIQUE,
    department_id INT REFERENCES departments(id),
    salary        NUMERIC(10,2) NOT NULL,
    email         VARCHAR(255) UNIQUE,
    joining_date  DATE NOT NULL,
    CONSTRAINT salary_check CHECK (salary >= 10000)
);

-- Payroll
CREATE TABLE payroll (
    id          SERIAL PRIMARY KEY,
    employee_id INT REFERENCES employees(id),
    month       DATE NOT NULL,
    net_salary  NUMERIC(10,2) NOT NULL
);

-- Attendance
CREATE TABLE attendance (
    id          SERIAL PRIMARY KEY,
    employee_id INT REFERENCES employees(id),
    attendance_date DATE NOT NULL,
    status      VARCHAR(20) NOT NULL
);
```

**Relationships**
- **Department ↔ Employee** – *One‑to‑Many*
- **Employee ↔ Attendance** – *One‑to‑Many*
- **Employee ↔ Payroll** – *One‑to‑Many*

---

### Module 2: Database Constraints

| Constraint | Example |
|------------|---------|
| **Primary Key** | `id SERIAL PRIMARY KEY`
| **Foreign Key** | `department_id INT REFERENCES departments(id)`
| **Unique** | `email VARCHAR(255) UNIQUE`
| **NOT NULL** | `salary NUMERIC NOT NULL`
| **CHECK** | `CHECK (salary >= 10000)` |

**Practical Task 1 – Apply Constraints**
```sql
-- Employees table already includes many constraints.
-- Add unique constraint for employee_id (if not defined):
ALTER TABLE employees ADD CONSTRAINT uq_employee_id UNIQUE (employee_id);

-- Add constraint for joining date not in future:
ALTER TABLE employees ADD CONSTRAINT chk_joining_date CHECK (joining_date <= CURRENT_DATE);

-- Ensure department name uniqueness (already defined in CREATE):
-- If adding later:
ALTER TABLE departments ADD CONSTRAINT uq_department_name UNIQUE (name);
```

---

### Module 3: Indexing

**Why Indexes?**
- Reduce full table scans.
- Speed up look‑ups, joins, sorting, grouping.

**Create Indexes**
```sql
-- Single‑column indexes
CREATE INDEX idx_employee_email ON employees(email);
CREATE INDEX idx_employee_employee_id ON employees(employee_id);
CREATE INDEX idx_employee_department ON employees(department_id);
CREATE INDEX idx_employee_joining_date ON employees(joining_date);
CREATE INDEX idx_employee_salary ON employees(salary);

-- Multi‑column (covering) index for common filter:
CREATE INDEX idx_emp_dept_salary ON employees(department_id, salary);
```

**Performance Measurement**
```sql
EXPLAIN ANALYZE SELECT * FROM employees WHERE email = 'john@example.com';
EXPLAIN ANALYZE SELECT * FROM employees WHERE department_id = 3 AND salary > 50000;
```
Observe `cost` and `actual time` before vs. after index creation.

---

### Module 4: PostgreSQL Query Optimization

**EXPLAIN** – shows the planner’s estimated cost.
**EXPLAIN ANALYZE** – executes the query and shows real timing.
```sql
EXPLAIN SELECT * FROM employees;
EXPLAIN ANALYZE SELECT * FROM employees WHERE department_id = 1;
```
Record the **Query Cost** and **Execution Time** for both indexed and non‑indexed versions.

---

### Module 5: Advanced SQL

| Function | Description |
|----------|-------------|
| `COUNT()` | Row count |
| `SUM()`   | Aggregate sum |
| `AVG()`   | Average value |
| `MIN()`   | Minimum value |
| `MAX()`   | Maximum value |
| `GROUP BY`| Group rows |
| `HAVING`  | Filter on aggregates |

**Sample Queries**
```sql
-- Highest‑paid employee
SELECT * FROM employees ORDER BY salary DESC LIMIT 1;

-- Lowest‑paid employee
SELECT * FROM employees ORDER BY salary ASC LIMIT 1;

-- Average salary by department
SELECT d.name, AVG(e.salary) AS avg_salary
FROM employees e
JOIN departments d ON e.department_id = d.id
GROUP BY d.name;

-- Employees joined this year
SELECT * FROM employees WHERE EXTRACT(YEAR FROM joining_date) = EXTRACT(YEAR FROM CURRENT_DATE);

-- Top 10 highest salaries
SELECT * FROM employees ORDER BY salary DESC LIMIT 10;

-- Total employees per department
SELECT d.name, COUNT(e.id) AS employee_count
FROM departments d
LEFT JOIN employees e ON e.department_id = d.id
GROUP BY d.name;

-- Departments with >20 employees
SELECT d.name, COUNT(e.id) AS emp_cnt
FROM departments d
JOIN employees e ON e.department_id = d.id
GROUP BY d.name
HAVING COUNT(e.id) > 20;

-- Employees with salary above department average
SELECT e.*
FROM employees e
JOIN (
    SELECT department_id, AVG(salary) AS dept_avg
    FROM employees
    GROUP BY department_id
) da ON e.department_id = da.department_id
WHERE e.salary > da.dept_avg;
```

---

### Module 6: Joins

**Types**
- `INNER JOIN` – rows with matching keys.
- `LEFT JOIN` – all left rows, nulls for non‑matches.
- `RIGHT JOIN` – all right rows.
- `FULL OUTER JOIN` – all rows from both sides.

**Example**
```sql
SELECT e.employee_id, e.first_name, d.name AS department_name
FROM employees e
INNER JOIN departments d ON e.department_id = d.id;
```

**Practical Task 5 – Reports**
```sql
-- Employee + Department
SELECT e.*, d.name AS department_name
FROM employees e
LEFT JOIN departments d ON e.department_id = d.id;

-- Employee + Payroll
SELECT e.*, p.month, p.net_salary
FROM employees e
LEFT JOIN payroll p ON e.id = p.employee_id;

-- Employee + Attendance
SELECT e.*, a.attendance_date, a.status
FROM employees e
LEFT JOIN attendance a ON e.id = a.employee_id;
```

---

### Module 7: Transactions

**ACID** – Atomicity, Consistency, Isolation, Durability.
```sql
BEGIN;
UPDATE employees SET salary = salary + 5000 WHERE id = 1;
COMMIT;
```
**Rollback Example**
```sql
BEGIN;
UPDATE employees SET salary = -1000; -- Intentional error
ROLLBACK;
```

---

### Module 8: Django Transactions

```python
from django.db import transaction
from .models import Employee, Payroll, AuditLog

def process_salary(employee_id, increment):
    with transaction.atomic():
        employee = Employee.objects.select_for_update().get(id=employee_id)
        employee.salary += increment
        employee.save()

        Payroll.objects.create(
            employee=employee,
            month=date.today().replace(day=1),
            net_salary=employee.salary
        )

        AuditLog.objects.create(
            action='salary_update',
            employee=employee,
            details=f'Incremented by {increment}'
        )
```
If any `save()` or `create()` raises an exception, the whole block rolls back.

---

### Module 9: Raw SQL in Django

```python
from django.db import connection

# Top salary report
with connection.cursor() as cursor:
    cursor.execute('''
        SELECT e.employee_id, e.first_name, e.salary
        FROM employees e
        ORDER BY e.salary DESC
        LIMIT 10;
    ''')
    rows = cursor.fetchall()
```
**Other Raw SQL Templates**
- **Department summary**
- **Monthly payroll report**
- **Attendance report** – adjust the SQL accordingly.

---

### Module 10: Query Optimization in Django ORM

| ORM Tool | Use Case |
|----------|----------|
| `select_related()` | Fetch related *ForeignKey* objects in a single join.
| `prefetch_related()` | Efficiently fetch *ManyToMany* or reverse *ForeignKey* collections.
| `values()` / `values_list()` | Retrieve dicts or tuples instead of full model instances.
| `annotate()` / `aggregate()` | Perform aggregations at the DB level.

**Examples**
```python
# Employee list with department (single query)
employees = Employee.objects.select_related('department').all()

# Department reports with employee count (annotation)
from django.db.models import Count
departments = Department.objects.annotate(employee_count=Count('employee'))

# Payroll report with prefetch (reduces N+1)
payrolls = Payroll.objects.select_related('employee').prefetch_related('employee__department')
```
**Performance Comparison** – capture `len(query)` and `django.db.connection.queries` before and after.

---

### Module 11: Database Backup & Restore

**Backup Script (`backup.sh` or Windows batch)**
```bash
#!/usr/bin/env bash
# Daily backup – store with date stamp
date=$(date +%Y-%m-%d)
pg_dump employee_management > /path/to/backup/employee_management_$date.sql
```
**Restore Script**
```bash
#!/usr/bin/env bash
# Usage: ./restore.sh 2024-10-01
DATE=$1
psql employee_management < /path/to/backup/employee_management_$DATE.sql
```
Add execution permissions (`chmod +x`).
Document the steps in `README.md`.

---

## Professional Project Structure
```
company_portal/
│
├── employees/          # Django app for employee CRUD
├── departments/        # Django app for department CRUD
├── payroll/            # Django app for payroll processing
├── attendance/         # Django app for attendance tracking
├── reports/            # Raw‑SQL and ORM report scripts
│   ├── sql/            # *.sql files (indexes.sql, reports.sql, backup.sql)
│   │   ├── indexes.sql
│   │   ├── reports.sql
│   │   └── backup.sql
│   └── python/        # Service scripts (e.g., payroll_service.py)
│       └── payroll_service.py
├── services/           # Business‑logic services (e.g., salary processing)
│   └── payroll_service.py
└── README.md
```

---

## Git Workflow & Jira Story

```bash
# Switch to development branch
git checkout development

# Pull latest changes
git pull origin development

# Create feature branch
git checkout -b feature/postgresql-optimization
```

**Commit Messages**
- `feat: add PostgreSQL constraints`
- `feat: create indexes for employee tables`
- `feat: implement payroll transaction service`
- `feat: optimize ORM queries`
- `feat: add backup and restore scripts`

**Jira Story**
- **Key**: HRMS‑OPT‑001
- **Title**: Optimize HRMS PostgreSQL Database
- **Description**: Implement constraints, indexes, transactions, raw SQL reports, and ORM performance improvements.
- **Acceptance Criteria**: (list as provided in the original task).

---

## Submission Checklist
- [ ] GitHub repository URL provided.
- [ ] SQL scripts (`indexes.sql`, `reports.sql`) committed.
- [ ] Query optimization report (cost & time screenshots).
- [ ] `EXPLAIN ANALYZE` screenshots attached.
- [ ] Backup & restore scripts added and documented.
- [ ] Pull request URL shared.
- [ ] Updated `README.md` with project overview, setup, and backup instructions.

---

*End of guide.*
