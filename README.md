# Student Enrollment System - Lab Exercise 10

Revised lab implementation based on the five-table design and sample data in the supplied [reference repository](https://github.com/Parimal1004/student-enrollment-system). The original [Render deployment](https://student-enrollment-system-ta7w.onrender.com/) has not been updated by this package. Publish this revision to a repository you are authorized to use and redeploy before submitting those final links.

## Features
- SQLite and MySQL selection in the sidebar; Python DB-API connections.
- Create, Read (including search), Update and Delete for Students, Instructors, Courses, Enrollments and Grades.
- Pre-filled update forms, confirmation before deletion, parameterized values, transaction commit/rollback and resource cleanup.
- Dashboard with counts and chart; reports with SQL joins and aggregation.
- Foreign-key restrictions prevent deleting records referenced by other records; remove dependent records first when appropriate.

## Local setup (Windows PowerShell)
Open the extracted folder in VS Code. Run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe init_db.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://localhost:8501. SQLite is the default. The included enrollment.db was regenerated from the reference schema and seed statements, not downloaded from the deployed server. init_db.py does not overwrite an existing database.

## MySQL setup (MySQL 8.0.16+)
Install/start MySQL Server. In MySQL Workbench, execute `mysql_schema.sql` on a fresh local database. Execute `seed.sql` once with `student_enrollment` selected (do not repeat if already seeded). In the application, select MySQL and enter the host, port (3306), username, password and database `student_enrollment`. For a remote deployment, configure a reachable MySQL server using environment variables MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD and MYSQL_DATABASE. Do not commit passwords. The schema is an adaptation of the reference SQLite schema; compatibility with the previous lab's actual MySQL database has not been verified.

## Render deployment
Push the application files to an authorized GitHub repository. In Render, connect that repository as a Python web service, set build command `pip install -r requirements.txt` and start command `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`. If using SQLite, the included database provides demo data; free ephemeral storage can reset on restart. Use a persistent disk or external database for durable storage. Do not publish real student data or allow unrestricted public edits of real records.

## Verification and screenshots
Run `python test_db.py` for isolated SQLite tests. This tests database operations, not the web UI. MySQL and Streamlit UI must be tested on your machine.

Use the instructions in `screenshots/README.txt` to capture genuine browser screenshots. Update the repository and deployment links in your submission after publishing. The supplied original repository and URL are references only until the revised code is deployed.
