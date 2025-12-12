# Assignment 1 — FastAPI Enrollment & Lesson Completion System

This project implements **Assignment 1**, focusing on core e-learning backend features using **FastAPI + SQLite + SQLAlchemy**.

The goal of Assignment 1 is to enable:
- Enrolling a user into a course  
- Completing a lesson  
- Tracking course progress  

---

# ✅ Features Implemented

### 1️⃣ **Enroll a User in a Course**
Users must be enrolled before accessing course content.

### 2️⃣ **Mark a Lesson as Completed**
A user can complete lessons only if they are enrolled.

### 3️⃣ **Calculate Course Progress**
Progress = (Completed Lessons ÷ Total Lessons) × 100

---

# 📂 Project Structure (Assignment 1 Only)

```
assignment_fresher_1/
  app/
    __init__.py
    db.py
    crud.py
    schemas.py
    main.py
  requirements.txt
  test.db   (auto-created)
  README_Assignment1.md
```

---

# 📦 Installation Instructions

### **1️⃣ Create & Activate Virtual Environment**
```
python -m venv venv
venv\Scripts\activate   # Windows
```

### **2️⃣ Install Required Packages**
```
pip install -r requirements.txt
```

### **3️⃣ Run the Server**
```
python -m uvicorn app.main:app --reload --port 5000
```

Open Swagger UI:
```
http://127.0.0.1:5000/docs
```

---

# 🚀 API Endpoints

## 1️⃣ Enroll User  
**POST** `/courses/{course_id}/enroll`

### Request Body:
```json
{
  "user_id": 1
}
```

### Response Example:
```json
{
  "id": 1,
  "user_id": 1,
  "course_id": 5
}
```

---

## 2️⃣ Mark Lesson as Completed  
**POST** `/lessons/{lesson_id}/complete`

### Request Body:
```json
{
  "user_id": 1
}
```

### Possible Responses:

#### ✔ Completed successfully
```json
{ "message": "completed" }
```

#### ⚠ Already completed
```json
{ "message": "already_completed" }
```

#### ❌ Not enrolled
```json
{
  "detail": "User not enrolled in course"
}
```

---

## 3️⃣ Get Course Progress  
**GET** `/users/{user_id}/courses/{course_id}/progress`

### Example Response:
```json
{
  "user_id": 1,
  "course_id": 5,
  "completed": 1,
  "total": 2,
  "progress": 50.0
}
```

---

# 🛠 Database Tables (Assignment 1)

| Table | Purpose |
|-------|---------|
| **users** | Stores user data |
| **courses** | Stores course info |
| **lessons** | Lesson metadata |
| **enrollments** | User ↔ Course relationship |
| **lesson_completions** | Completed lessons |

The DB file is automatically created as:
```
assignment_fresher_1/test.db
```

---

# ✔ Assignment Requirements Satisfied

### Requirement | Status
| Feature | Status |
|---------|--------|
| User Enrollment | ✔ Implemented |
| Lesson Completion | ✔ Implemented |
| Progress Calculation | ✔ Implemented |
| Proper Error Handling | ✔ Done |
| SQLite + SQLAlchemy Integration | ✔ Completed |

---

🚀
