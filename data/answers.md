
## 1. Why does Pydantic accept a missing employee while the service marks it INVALID?

Pydantic validates the structure and data types of an expense. Since employee is optional, a missing employee is structurally valid. The service layer applies the company's business rules and classifies that expense as INVALID.

## 2. If the company moved from PostgreSQL to another database, which files would change and which would stay the same?

database.py, repository.py, seed_db.py, database configuration and the database schema would need changes. main.py, models.py, service.py and load_csv.py could remain unchanged if the same data structure and repository function contracts were preserved.

## 3. Why do we use WHERE id = %s with a tuple instead of an f-string?

Parameterized queries separate SQL statements from input values. This allows the database driver to bind values safely, prevents SQL injection and handles data types correctly.