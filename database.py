import sqlite3

DB_PATH = "campus_erp.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    with get_db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            age INTEGER CHECK(age BETWEEN 16 AND 45),
            gender TEXT NOT NULL,
            course TEXT NOT NULL,
            marks INTEGER CHECK(marks BETWEEN 0 AND 100),
            attendance TEXT NOT NULL DEFAULT 'Present',
            fee_plan TEXT NOT NULL DEFAULT 'Full Semester',
            total_fee INTEGER NOT NULL DEFAULT 60000,
            paid_fee INTEGER NOT NULL DEFAULT 0,
            fee_start_date TEXT NOT NULL,
            fee_due_date TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS attendance_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            log_date TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS announcements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            branch TEXT NOT NULL,
            audience TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'Normal',
            title TEXT NOT NULL,
            body TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_DATE
        );

        CREATE TABLE IF NOT EXISTS student_issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            branch TEXT NOT NULL,
            category TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            hod_note TEXT DEFAULT '',
            created_at TEXT DEFAULT CURRENT_DATE,
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
        );
        """)
