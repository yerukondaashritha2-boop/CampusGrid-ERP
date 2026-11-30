# database.py — SQLite Schema: Students + Fee Duration + Branch Announcements + Issues
import sqlite3
from datetime import datetime, date

DB_NAME = "campus_erp.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        # 1. Students + Fee Payment Duration & Installment Plan
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL CHECK(age BETWEEN 16 AND 45),
                gender TEXT NOT NULL,
                course TEXT NOT NULL,
                marks REAL NOT NULL CHECK(marks BETWEEN 0 AND 100),
                attendance_status TEXT NOT NULL DEFAULT 'Present',
                fee_plan TEXT NOT NULL DEFAULT 'Full Semester',
                total_fee REAL NOT NULL DEFAULT 60000,
                paid_fee REAL NOT NULL DEFAULT 0,
                fee_start_date TEXT NOT NULL,
                fee_due_date TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        # 2. Dated Attendance Logs
        conn.execute("""
            CREATE TABLE IF NOT EXISTS attendance_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                log_date TEXT NOT NULL,
                status TEXT NOT NULL,
                UNIQUE(student_id, log_date),
                FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
            )
        """)

        # 3. College Main & Branch-Separated Announcements (HOD vs Student Audience)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS announcements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                branch TEXT NOT NULL DEFAULT 'College Main', -- 'College Main', 'CSE', 'ECE', 'AI & ML', 'IoT'
                audience TEXT NOT NULL DEFAULT 'Everyone',   -- 'Everyone', 'Students', 'HOD'
                priority TEXT NOT NULL DEFAULT 'Normal',
                author TEXT NOT NULL,
                body TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        # 4. Student Issues & Previous Issue Resolution History
        conn.execute("""
            CREATE TABLE IF NOT EXISTS student_issues (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium',
                status TEXT NOT NULL DEFAULT 'Open',         -- 'Open', 'In Review', 'Resolved'
                subject TEXT NOT NULL,
                description TEXT NOT NULL,
                hod_note TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
            )
        """)
        conn.commit()
