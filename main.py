# main.py — FastAPI Backend with Fee Duration, Branch Notices & Issue History
from datetime import datetime, date
from typing import List
from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from database import get_connection, init_db

app = FastAPI(title="CampusGrid ERP")
templates = Jinja2Templates(directory="templates")

@app.on_event("startup")
def startup():
    init_db()

# 1. Dashboard with Role & Branch Separation
@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, role: str = "hod", branch: str = "All"):
    with get_connection() as conn:
        if branch != "All":
            students = conn.execute("SELECT * FROM students WHERE course = ? ORDER BY id DESC", (branch,)).fetchall()
            notices = conn.execute(
                "SELECT * FROM announcements WHERE branch IN ('College Main', ?) ORDER BY id DESC", (branch,)
            ).fetchall()
        else:
            students = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
            notices = conn.execute("SELECT * FROM announcements ORDER BY id DESC").fetchall()

        if role == "student":
            notices = [n for n in notices if n["audience"] != "HOD"]

        issues = conn.execute("""
            SELECT i.*, s.name AS student_name, s.course
            FROM student_issues i JOIN students s ON i.student_id = s.id
            ORDER BY i.id DESC
        """).fetchall()

    return templates.TemplateResponse("dashboard.html", {
        "request": request, "role": role, "branch": branch,
        "students": students, "notices": notices, "issues": issues
    })

# 2. Record Fee Payment or Extend Fee Duration Window
@app.post("/students/{student_id}/fee-update")
def update_fee_duration(student_id: int, add_payment: float = Form(0), new_due_date: str = Form(...)):
    with get_connection() as conn:
        s = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        if not s:
            raise HTTPException(status_code=404, detail="Student not found")
        new_paid = min(s["total_fee"], s["paid_fee"] + add_payment)
        conn.execute(
            "UPDATE students SET paid_fee = ?, fee_due_date = ? WHERE id = ?",
            (new_paid, new_due_date, student_id)
        )
        conn.commit()
    return RedirectResponse(url="/", status_code=303)

# 3. Publish Main College or Branch-Specific Announcement
@app.post("/announcements/add")
def add_announcement(
    title: str = Form(...),
    branch: str = Form("College Main"),
    audience: str = Form("Everyone"),
    priority: str = Form("Normal"),
    body: str = Form(...)
):
    author = "College Administration" if branch == "College Main" else f"HOD — {branch}"
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO announcements (title, branch, audience, priority, author, body, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (title, branch, audience, priority, author, body, date.today().isoformat()))
        conn.commit()
    return RedirectResponse(url="/", status_code=303)

# 4. Raise Student Issue & HOD Resolution Workflow
@app.post("/issues/add")
def create_issue(
    student_id: int = Form(...),
    category: str = Form(...),
    priority: str = Form("Medium"),
    subject: str = Form(...),
    description: str = Form(...)
):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO student_issues (student_id, category, priority, status, subject, description, created_at)
            VALUES (?, ?, ?, 'Open', ?, ?, ?)
        """, (student_id, category, priority, subject, description, date.today().isoformat()))
        conn.commit()
    return RedirectResponse(url="/", status_code=303)

@app.post("/issues/{issue_id}/resolve")
def resolve_issue(issue_id: int, status: str = Form("Resolved"), hod_note: str = Form(...)):
    with get_connection() as conn:
        conn.execute(
            "UPDATE student_issues SET status = ?, hod_note = ? WHERE id = ?",
            (status, hod_note, issue_id)
        )
        conn.commit()
    return RedirectResponse(url="/", status_code=303)
