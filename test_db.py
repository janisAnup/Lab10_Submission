"""SQLite integration test; uses an isolated temporary copy of the database."""
import shutil
import tempfile
from pathlib import Path
import sqlite3
import db
from db import Database

def main():
    original = db.DB_PATH
    with tempfile.TemporaryDirectory() as folder:
        db.DB_PATH = Path(folder) / 'test.db'
        shutil.copyfile(original, db.DB_PATH)
        try:
            d = Database()
            for table, record, updated in [
                ('STUDENT', (9999, 'Lab Test', 21, 'lab10@example.com'), ('Lab Updated', 22, 'lab10@example.com')),
                ('INSTRUCTOR', (9999, 'Lab Instructor', 'MCA'), ('Lab Instructor', 'CS')),
                ('COURSE', (9999, 'Lab Course', 201, 3), ('Lab Course Updated', 201, 4)),
                ('ENROLL', (9999, 4, 101, '2026-12-04'), (4, 102, '2026-12-04')),
                ('GRADE', (9999, 5, 'B'), (5, 'A')),
            ]:
                pk = db.TABLES[table][0]
                assert d.create(table, record) == 1
                assert d.read(table, pk, '9999')[1] == [record]
                assert d.update(table, 9999, updated) == 1
                assert d.read(table, pk, '9999')[1] == [(9999, *updated)]
                assert d.delete(table, 9999) == 1
                assert not d.read(table, pk, '9999')[1]
                print(f'PASS {table}: create, search/read, update, delete')
            try:
                d.create('STUDENT', (9999, 'Invalid', 100, 'invalid@example.com'))
                raise AssertionError('Constraint should reject invalid age')
            except sqlite3.IntegrityError:
                assert not d.read('STUDENT', 'student_id', '9999')[1]
                print('PASS constraint rejection and rollback')
            assert not d.read('STUDENT', 'name', "' OR 1=1 --")[1]
            print('PASS parameterized search')
            print('SQLite integration tests passed. MySQL and Streamlit browser not tested.')
        finally:
            db.DB_PATH = original

if __name__ == '__main__':
    main()
