from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent

def main():
    path = ROOT / 'enrollment.db'
    if path.exists():
        print('Database already exists; leaving it unchanged.')
        return
    conn = sqlite3.connect(path)
    try:
        conn.execute('PRAGMA foreign_keys = ON')
        conn.executescript((ROOT / 'schema.sql').read_text() + '\nBEGIN;\n' + (ROOT / 'seed.sql').read_text() + '\nCOMMIT;')
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    print('Database initialized.')

if __name__ == '__main__':
    main()
