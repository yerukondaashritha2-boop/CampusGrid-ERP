from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from database import get_db, init_db

app = FastAPI(title="CampusGrid ERP")
templates = Jinja2Templates(directory="templates")
init_db()

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, role: str = "hod", branch: str = "All"):
    with get_db() as conn:
        if branch == "All":
            students = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
            notices = conn.execute("SELECT * FROM announcements ORDER BY id DESC").fetchall()
            issues = conn.execute("SELECT * FROM student_issues ORDER BY id DESC").fetchall()
        else:
            students = conn.execute("SELECT * FROM students WHERE course = ?", (branch,)).fetchall()
            notices = conn.execute("SELECT * FROM announcements WHERE branch IN ('College Main', ?)", (branch,)).fetchall()
            issues = conn.execute("SELECT * FROM student_issues WHERE branch = ?", (branch,)).fetchall()
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "role": role,
        "branch": branch,
        "students": students,
        "notices": notices,
        "issues": issues,
    })

@app.post("/students/{student_id}/fee-update")
def update_fee(student_id: int, add_payment: int = Form(0), new_due_date: str = Form(...)):
    with get_db() as conn:
        conn.execute(
            "UPDATE students SET paid_fee = MIN(total_fee, paid_fee + ?), fee_due_date = ? WHERE id = ?",
            (add_payment, new_due_date, student_id),
        )
    return RedirectResponse("/", status_code=303)

@app.post("/announcements/add")
def add_announcement(
    branch: str = Form(...),
    audience: str = Form(...),
    priority: str = Form("Normal"),
    title: str = Form(...),
    body: str = Form(...),
):
    with get_db() as conn:
        conn.execute(
            "INSERT INTO announcements (branch, audience, priority, title, body) VALUES (?, ?, ?, ?, ?)",
            (branch, audience, priority, title, body),
        )
    return RedirectResponse("/", status_code=303)

@app.post("/issues/{issue_id}/resolve")
def resolve_issue(issue_id: int, status: str = Form("Resolved"), hod_note: str = Form(...)):
    with get_db() as conn:
        conn.execute(
            "UPDATE student_issues SET status = ?, hod_note = ? WHERE id = ?",
            (status, hod_note, issue_id),
        )
    return RedirectResponse("/", status_code=303)

@app.get("/api/students")
def api_students():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM students").fetchall()
    return {"count": len(rows), "students": [dict(r) for r in rows]}
