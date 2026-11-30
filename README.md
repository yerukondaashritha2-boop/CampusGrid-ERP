# 🎓 CampusGrid ERP — Student Management & Campus Operations Suite

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_App-2563EB?style=for-the-badge&logo=githubpages&logoColor=white)](https://yerukondaashritha2-boop.github.io/CampusGrid-ERP/)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Jinja2](https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)

> 🚀 **Live Preview:** [https://yerukondaashritha2-boop.github.io/CampusGrid-ERP/](https://yerukondaashritha2-boop.github.io/CampusGrid-ERP/)

---

## 📌 About the Project

**CampusGrid ERP** is a full-stack web application built with **Python, FastAPI, SQLite, HTML, CSS (Tailwind), and Jinja2** as part of my Full Stack Development journey.

Instead of managing student records, daily attendance, fee schedules, department notices, and student grievances across manual registers and disconnected spreadsheets, CampusGrid ERP unifies everything into a single modern portal with dedicated **HOD / Admin** and **Student** workspaces.

---

## ✨ Key Features

### 1. Executive Dashboard & Live Analytics
* **Real-Time KPI Cards:** Track enrolled students, daily present/absent counts, class average marks, distinction count, pending fee dues, and open student issues at a glance.
* **Branch-Wise Analytics:** Visual attendance and fee collection progress bars separated across **CSE, ECE, AI & ML, and IoT**.
* **Priority Action Queue:** Highlights overdue fee accounts and unresolved student tickets requiring immediate HOD attention.

### 2. Dual Workspace Separation (HOD / Admin vs. Student Portal)
* **HOD / Admin Portal:** Filter the entire workspace by **All Branches** or an individual department (`CSE`, `ECE`, `AI & ML`, `IoT`), perform full student CRUD, approve fee extensions, publish circulars, and resolve tickets.
* **Student Portal:** Personalized view showing individual attendance eligibility (`<75%` warnings), fee countdowns, branch-specific notices (with HOD-only circulars hidden), printable fee receipts, and personal ticket history.

### 3. Student Directory & Smart Attendance
* **Full CRUD Operations:** Add, view, update, and delete student profiles (`name`, `age`, `gender`, `branch`, `marks`, `attendance`, and fee details) with server-side validation.
* **Instant & Bulk Attendance:** Toggle individual attendance in one click or select multiple students for bulk Present/Absent updates.
* **Search, Multi-Filter & CSV Export:** Search by name or Roll ID, combine branch/attendance/fee filters, and export filtered lists to `.csv`.
* **360° Student Profile:** View academic performance badges (*Distinction*, *Pass*, *Needs Attention*), dated attendance history, and an automated audit trail.

### 4. Fee Payment Duration & Installment Tracker
* **Payment Windows:** Define exact start and due dates (`fee_start_date` → `fee_due_date`) with live remaining-day countdowns and overdue day alerts.
* **Installment Plans:** Support *Full Semester*, *2 Installments*, and *3 Installments* tracking.
* **Collect & Extend:** HODs/Admins can record partial payments, extend due dates, and generate **printable official fee receipts** (`@media print`).

### 5. College Main & Branch-Separated Notice Board
* **Pinned Main College Announcements:** Campus-wide announcements (exam schedules, hall tickets, academic calendars) highlighted prominently on the dashboard.
* **Branch & Audience Isolation:** Separate circulars by branch (`College Main`, `CSE`, `ECE`, `AI & ML`, `IoT`) and target audience (**Student Purpose**, **HOD / Faculty Only**, or **Everyone**).

### 6. Student Issues & Previous Issue History
* **Grievance Ticketing:** Students or staff can raise categorized issues (*Fee & Billing*, *Attendance*, *Academics & Marks*, *Lab & Infrastructure*).
* **Permanent Resolution History:** Tracks active tickets (`Open`, `In Review`) alongside **previous resolved issues** and HOD resolution remarks directly inside each student's profile.

---

## 🛠️ Technologies Used

| Layer | Technology |
| :--- | :--- |
| **Backend Framework** | Python, FastAPI, Uvicorn |
| **Database** | SQLite3 (Relational schema with foreign keys & constraints) |
| **Frontend & Templating** | HTML5, CSS3 / Tailwind CSS, Jinja2, JavaScript |
| **Data Formats** | Server-Rendered HTML + Hybrid JSON API (`/api/students`) + CSV Export |

---

## 📂 Project Structure

```text
CampusGrid-ERP/
├── index.html               # Standalone interactive web UI (hosted on GitHub Pages)
├── main.py                  # FastAPI routes, PRG redirects, role/branch filtering & JSON API
├── database.py              # SQLite connection helper & 4-table relational schema initialization
├── requirements.txt         # Python dependencies
├── campus_erp.db            # Auto-generated SQLite database file (ignored in git)
├── templates/
│   └── dashboard.html       # Jinja2 dynamic UI template
└── README.md                # Project documentation
```

---

## 🗄️ Database Schema Overview

CampusGrid ERP uses 4 normalized SQLite tables initialized automatically on startup:

1. **`students`** — Stores student profile info, branch, marks, attendance status, installment plan, fee totals, and payment duration (`fee_start_date`, `fee_due_date`).
2. **`attendance_logs`** — Stores dated daily attendance entries per student (`student_id`, `log_date`, `status`).
3. **`announcements`** — Stores college-wide and branch-separated circulars with `branch`, `audience` (`Everyone`, `Students`, `HOD`), and `priority`.
4. **`student_issues`** — Stores open and historical resolved student tickets linked via `student_id`, including `category`, `status`, and `hod_note`.

---

## 🚀 How to Run Locally

### Step 1: Clone the Repository
```bash
git clone https://github.com/yerukondaashritha2-boop/CampusGrid-ERP.git
cd CampusGrid-ERP
```

### Step 2: Create & Activate a Virtual Environment

**Windows (PowerShell / CMD):**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Packages
```bash
pip install -r requirements.txt
```
*(Or install directly: `pip install fastapi uvicorn jinja2 python-multipart`)*

### Step 4: Start the FastAPI Server
```bash
uvicorn main:app --reload
```

### Step 5: Open in Your Browser
* **Web Application:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
* **Interactive Swagger API Docs:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔌 Core Routes & Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Render main dashboard with role (`hod`/`student`) & branch scope |
| `POST` | `/students/{student_id}/fee-update` | Record installment payment or extend fee payment due date |
| `POST` | `/announcements/add` | Publish Main College or branch-specific notice with audience targeting |
| `POST` | `/issues/add` | Log a new student grievance or request ticket |
| `POST` | `/issues/{issue_id}/resolve` | Update issue status and save permanent HOD resolution remarks |
| `GET` | `/api/students` | Hybrid JSON API returning structured student & fee records |

---

## 📚 What I Learned

While designing and building **CampusGrid ERP**, I learned how to:
* Build fast, structured full-stack web applications using **FastAPI** and **Jinja2**.
* Design multi-table **SQLite** schemas with `CHECK` constraints and `FOREIGN KEY` relationships (`ON DELETE CASCADE`).
* Implement complete **CRUD** workflows using the **Post/Redirect/Get (PRG)** pattern (`303 See Other`) to prevent duplicate form submissions.
* Apply role-based and branch-scoped filtering to separate **HOD** and **Student** experiences cleanly.
* Validate user inputs (age ranges, marks bounds, fee payment windows) and handle edge cases gracefully.
* Build an enterprise-grade, responsive SaaS UI with printable receipts (`@media print`) and client/server CSV exports.

---

## 🔮 Future Improvements

* Add JWT / Session-based Authentication with password hashing for HODs and students.
* Automated email or SMS reminders when fee payment windows are within 5 days of expiry.
* Bulk student onboarding via `.csv` / Excel upload.
* Interactive monthly attendance trend charts.

---

## 👤 Author

**Ashritha Yerukonda**  
* GitHub: [@yerukondaashritha2-boop](https://github.com/yerukondaashritha2-boop)
* LinkedIn: [Ashritha Yerukonda](https://www.linkedin.com/in/ashritha-yerukonda)

---

> ⭐ If you found this project helpful, feel free to star the repository!
