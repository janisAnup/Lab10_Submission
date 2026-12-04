# Student Enrollment Management System

A web-based Student Enrollment Management System developed using
Python, Streamlit and DB-API as part of Lab Exercise 10 for
Python Programming (MCA411-2).

The application provides an interactive interface for managing students,
courses, instructors, enrollments and grades using both SQLite and
MySQL databases.

## Features

- Interactive dashboard with database statistics and charts.
- Support for both SQLite and MySQL databases.
- Dynamic database selection through the sidebar.
- Complete CRUD operations:
  - Create new records.
  - Read, search and filter existing records.
  - Update existing records.
  - Delete records with user confirmation.
- Input validation and exception handling.
- Parameterized SQL queries to prevent SQL injection.
- Transaction management using commit() and rollback().
- Primary key and foreign key constraints.
- Reports using SQL joins, grouping and aggregation.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application logic |
| Streamlit | Web application interface |
| SQLite | Local database |
| MySQL | Relational database |
| Pandas | Data processing and tabular representation |
| Python DB-API | Database connectivity |
| GitHub | Version control |
| Streamlit Community Cloud | Web deployment |

## Application Modules

### Dashboard
Displays the total number of students, instructors, courses
and enrollments, along with course-wise enrollment statistics.

### Students
Manage student details, including student ID, name, age and email.

### Courses
Manage course information, assigned instructors and credits.

### Instructors
Manage instructor details and departments.

### Enrollments
Manage student enrollment in available courses.

### Grades
Manage grades assigned to student enrollments.

### Reports
Generate database reports, including:

- Students enrolled in courses.
- Students not enrolled in any course.
- Course-wise student count.
- Average grade points per course.

## Database Structure

The application uses five related database tables.

| Table | Primary Key | Description |
|-------|-------------|-------------|
| STUDENT | student_id | Stores student details |
| INSTRUCTOR | instructor_id | Stores instructor details |
| COURSE | course_id | Stores course information |
| ENROLL | enroll_id | Stores student enrollments |
| GRADE | grade_id | Stores student grades |

### Entity Relationship Diagram

```mermaid
erDiagram
    STUDENT ||--o{ ENROLL : enrolls
    COURSE ||--o{ ENROLL : contains
    INSTRUCTOR o|--o{ COURSE : teaches
    ENROLL ||--o| GRADE : receives
```

## Application Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[Input Validation]
    C --> D[Python DB-API]
    D --> E{Database Selection}
    E --> F[SQLite]
    E --> G[MySQL]
    F --> H[Query Results]
    G --> H
    H --> B
```

## Project Structure

```text
Student-Enrollment-System/
|
|-- app.py
|-- db.py
|-- init_db.py
|-- enrollment.db
|-- schema.sql
|-- mysql_schema.sql
|-- seed.sql
|-- test_db.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Installation and Setup

### 1. Create a virtual environment

```powershell
python -m venv .venv
```

### 2. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Initialize the SQLite database

```powershell
python init_db.py
```

### 5. Run the application

```powershell
python -m streamlit run app.py
```

The application can be accessed locally at:

http://localhost:8501

## MySQL Configuration

1. Install MySQL Server and MySQL Workbench.
2. Connect to the local MySQL server.
3. Execute the `mysql_schema.sql` file.
4. Select the `student_enrollment` database.
5. Execute `seed.sql` to populate the tables with sample records.
6. Commit the transaction if auto-commit is disabled.
7. Select MySQL from the Streamlit sidebar.
8. Enter the database connection details.

| Parameter | Value |
|-----------|-------|
| Host | localhost |
| Port | 3306 |
| Username | root |
| Password | Local MySQL password |
| Database | student_enrollment |

Database passwords are not stored in the source code.

## Database Testing

The SQLite database functionality can be tested by executing:

```powershell
python test_db.py
```

The tests verify:

- Record creation.
- Record retrieval and search.
- Record modification.
- Record deletion.
- Constraint validation.
- Transaction rollback.
- Parameterized queries.

## Deployment

The application is configured for deployment using Streamlit
Community Cloud.

Deployment configuration:

- Branch: main
- Main file: app.py
- Dependencies: requirements.txt

The online application uses SQLite. MySQL connectivity can be
demonstrated locally using a running MySQL server.

## Live Application

[Open Student Enrollment System](https://student--enrollment.streamlit.app/)

## Reference

The database design and initial sample data were adapted from:

[Student Enrollment System - Reference Repository](https://github.com/Parimal1004/student-enrollment-system)

## Academic Details

- **Name:** Janis Anup
- **Register Number:** 2647230
- **Course:** Master of Computer Applications
- **Subject:** Python Programming (MCA411-2)
- **Experiment:** Lab Exercise 10
- **Institution:** CHRIST (Deemed to be University)