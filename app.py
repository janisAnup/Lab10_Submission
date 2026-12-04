import os
import re
from datetime import date
import pandas as pd
import streamlit as st
from db import Database, TABLES

st.set_page_config(page_title='Student Enrollment System', page_icon='🎓', layout='wide')
st.sidebar.title('Enrollment System')
engine = st.sidebar.radio('Database', ['SQLite', 'MySQL'])
config = {}
if engine == 'MySQL':
    config = dict(host=st.sidebar.text_input('Host', os.getenv('MYSQL_HOST', 'localhost')),
                  port=st.sidebar.number_input('Port', 1, 65535, int(os.getenv('MYSQL_PORT', '3306'))),
                  user=st.sidebar.text_input('User', os.getenv('MYSQL_USER', 'root')),
                  password=st.sidebar.text_input('Password', os.getenv('MYSQL_PASSWORD', ''), type='password'),
                  database=st.sidebar.text_input('Database name', os.getenv('MYSQL_DATABASE', 'student_enrollment')))
db = Database(engine, **config)
try:
    db.query('SELECT 1')
    st.sidebar.success('Connected: ' + engine)
except Exception as exc:
    st.error(f'Database connection failed: {exc}')
    st.stop()

pages = {'Students':'STUDENT', 'Courses':'COURSE', 'Instructors':'INSTRUCTOR', 'Enrollments':'ENROLL', 'Grades':'GRADE'}
page = st.sidebar.radio('Navigate', ['Dashboard', *pages, 'Reports'])

def frame(result):
    columns, rows = result
    return pd.DataFrame(rows, columns=columns)

def show(result):
    df = frame(result)
    if df.empty:
        st.info('No records found.')
    else:
        st.dataframe(df, use_container_width=True, hide_index=True)

def form_fields(table, defaults):
    values = []
    for field in TABLES[table][1:]:
        value = defaults.get(field)
        label = field.replace('_', ' ').title()
        foreign = {('COURSE','instructor_id'):'INSTRUCTOR', ('ENROLL','student_id'):'STUDENT', ('ENROLL','course_id'):'COURSE', ('GRADE','enroll_id'):'ENROLL'}
        if (table, field) in foreign:
            target = foreign[(table, field)]
            cols, rows = db.read(target)
            options = [r[0] for r in rows]
            if table == 'COURSE':
                options = [None] + options
            names = {r[0]: f'{r[0]} - {r[1]}' for r in rows}
            if not options:
                st.warning(f'Create a {target.lower()} record first.')
                values.append(None)
                continue
            val = st.selectbox(label, options, index=options.index(value) if value in options else 0, format_func=lambda x, names=names: names.get(x, 'None'))
        elif field == 'age':
            val = st.number_input(label, 1, 99, int(value or 20))
        elif field == 'credits':
            val = st.number_input(label, 1, 10, int(value or 3))
        elif field == 'grade':
            grades = ['A','B','C','D','F']
            val = st.selectbox(label, grades, index=grades.index(value) if value in grades else 0)
        elif field == 'enroll_date':
            val = st.date_input(label, date.fromisoformat(str(value)) if value else date.today()).isoformat()
        else:
            val = st.text_input(label, value=str(value or ''), max_chars=100 if field == 'email' else 50).strip()
            if field in ('email','department') and not val:
                val = None
        values.append(val)
    return values

def validate(table, values):
    record = dict(zip(TABLES[table][1:], values))
    for key in ('name','course_name'):
        if key in record and not record[key]:
            raise ValueError(f'{key.replace("_", " ").title()} is required.')
    if record.get('email') and not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', record['email']):
        raise ValueError('Enter a valid email address.')
    if table in ('ENROLL','GRADE') and any(v is None for v in values):
        raise ValueError('Select the required related records.')

st.title('Student Enrollment System')
try:
    if page == 'Dashboard':
        st.subheader('Dashboard')
        for col, label, table in zip(st.columns(4), ['Students','Courses','Instructors','Enrollments'], ['STUDENT','COURSE','INSTRUCTOR','ENROLL']):
            col.metric(label, db.query(f'SELECT COUNT(*) FROM {table}')[1][0][0])
        data = frame(db.query('SELECT c.course_name, COUNT(e.student_id) AS total_students FROM COURSE c LEFT JOIN ENROLL e ON c.course_id=e.course_id GROUP BY c.course_id, c.course_name'))
        st.subheader('Course-wise student count')
        if not data.empty:
            st.bar_chart(data.set_index('course_name'))
    elif page == 'Reports':
        for label, sql in [
            ('Students enrolled in courses', 'SELECT s.name, c.course_name FROM STUDENT s JOIN ENROLL e ON s.student_id=e.student_id JOIN COURSE c ON c.course_id=e.course_id'),
            ('Students not enrolled', 'SELECT s.name FROM STUDENT s WHERE NOT EXISTS (SELECT 1 FROM ENROLL e WHERE e.student_id=s.student_id)'),
            ('Course-wise count', 'SELECT c.course_name, COUNT(e.student_id) AS total_students FROM COURSE c LEFT JOIN ENROLL e ON c.course_id=e.course_id GROUP BY c.course_id,c.course_name'),
            ('Average grade points', "SELECT c.course_name, AVG(CASE g.grade WHEN 'A' THEN 4 WHEN 'B' THEN 3 WHEN 'C' THEN 2 WHEN 'D' THEN 1 WHEN 'F' THEN 0 END) AS average_points FROM COURSE c JOIN ENROLL e ON c.course_id=e.course_id JOIN GRADE g ON e.enroll_id=g.enroll_id GROUP BY c.course_id,c.course_name")]:
            st.subheader(label)
            show(db.query(sql))
    else:
        table = pages[page]
        st.subheader(page)
        operation = st.radio('Operation', ['Create','Read','Update','Delete'], horizontal=True, key=f'op_{engine}_{table}')
        cols, rows = db.read(table)
        records = {r[0]: dict(zip(cols,r)) for r in rows}
        if operation == 'Read':
            field = st.selectbox('Search by', list(cols))
            term = st.text_input('Search value')
            show(db.read(table, field, term) if term else db.read(table))
        elif operation == 'Create':
            with st.form(f'create_{engine}_{table}'):
                record_id = st.number_input(cols[0].replace('_',' ').title(), min_value=1, max_value=2147483647, value=max(records, default=0)+1)
                values = form_fields(table, {})
                if st.form_submit_button('Insert record'):
                    validate(table, values)
                    db.create(table, (record_id, *values))
                    st.success(f'Record {record_id} inserted successfully.')
            show(db.read(table))
        elif not records:
            st.info('No records found.')
        else:
            record_id = st.selectbox('Select record ID', list(records), key=f'id_{engine}_{table}_{operation}')
            if operation == 'Update':
                with st.form(f'update_{engine}_{table}_{record_id}'):
                    values = form_fields(table, records[record_id])
                    if st.form_submit_button('Update record'):
                        validate(table, values)
                        db.update(table, record_id, values)
                        st.success(f'Record {record_id} saved successfully.')
            else:
                st.dataframe(pd.DataFrame([records[record_id]]), hide_index=True)
                confirmed = st.checkbox('Confirm deletion of this record', key=f'confirm_{engine}_{table}_{record_id}')
                if st.button('Delete record', disabled=not confirmed):
                    if db.delete(table, record_id):
                        st.success(f'Record {record_id} deleted successfully.')
                    else:
                        st.info('Record no longer exists.')
            show(db.read(table))
except Exception as exc:
    st.error(f'Operation failed: {exc}')
