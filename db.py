import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / 'enrollment.db'
TABLES = {
    'STUDENT': ('student_id', 'name', 'age', 'email'),
    'INSTRUCTOR': ('instructor_id', 'name', 'department'),
    'COURSE': ('course_id', 'course_name', 'instructor_id', 'credits'),
    'ENROLL': ('enroll_id', 'student_id', 'course_id', 'enroll_date'),
    'GRADE': ('grade_id', 'enroll_id', 'grade'),
}

class Database:
    def __init__(self, engine='SQLite', **config):
        if engine not in ('SQLite', 'MySQL'):
            raise ValueError('Unsupported database')
        self.engine, self.config = engine, config
        self.p = '?' if engine == 'SQLite' else '%s'

    def connect(self):
        if self.engine == 'SQLite':
            conn = sqlite3.connect(DB_PATH)
            conn.execute('PRAGMA foreign_keys = ON')
            return conn
        import mysql.connector
        return mysql.connector.connect(**self.config)

    def query(self, sql, params=()):
        conn = self.connect()
        cur = None
        try:
            cur = conn.cursor()
            cur.execute(sql, tuple(params))
            columns = [col[0] for col in cur.description]
            return columns, cur.fetchall()
        finally:
            try:
                if cur is not None:
                    cur.close()
            finally:
                conn.close()

    def action(self, sql, params=()):
        conn = self.connect()
        cur = None
        try:
            cur = conn.cursor()
            cur.execute(sql, tuple(params))
            count = cur.rowcount
            conn.commit()
            return count
        except Exception:
            conn.rollback()
            raise
        finally:
            try:
                if cur is not None:
                    cur.close()
            finally:
                conn.close()

    def create(self, table, values):
        cols = TABLES[table]
        return self.action(f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join([self.p]*len(cols))})", values)

    def read(self, table, field=None, term=None):
        cols = TABLES[table]
        sql = f'SELECT * FROM {table}'
        params = ()
        if field is not None:
            if field not in cols:
                raise ValueError('Invalid search field')
            # CAST differs by DB; LIKE is parameterized and supports text and numeric fields.
            cast = 'TEXT' if self.engine == 'SQLite' else 'CHAR'
            sql += f' WHERE CAST({field} AS {cast}) LIKE {self.p}'
            params = (f'%{term}%',)
        return self.query(sql + f' ORDER BY {cols[0]}', params)

    def update(self, table, record_id, values):
        pk, *cols = TABLES[table]
        assignments = ', '.join(f'{c} = {self.p}' for c in cols)
        return self.action(f'UPDATE {table} SET {assignments} WHERE {pk} = {self.p}', (*values, record_id))

    def delete(self, table, record_id):
        pk = TABLES[table][0]
        return self.action(f'DELETE FROM {table} WHERE {pk} = {self.p}', (record_id,))
