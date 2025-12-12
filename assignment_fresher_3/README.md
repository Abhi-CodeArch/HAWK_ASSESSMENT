# Assignment 3 — FastAPI Lessons & Progress Tracking System

This project implements **Assignment 3**, expanding the e-learning backend with complete **Lesson Management + Lesson Completion + Progress Tracking** using **FastAPI + SQLite + SQLAlchemy**.

Assignment 3 focuses ONLY on lesson-related functionality.

---

# ✅ Features Implemented (Assignment 3 Scope)

### 📘 1️⃣ Add Lessons to a Course
- Each lesson belongs to a course.
- Lessons have a title and a position (ordering).

### 📘 2️⃣ Get All Lessons for a Course
- Returns list of lessons sorted by position.

### 📘 3️⃣ Mark a Lesson as Completed
- A user can complete a lesson only if:
  - The lesson exists  
  - The user is enrolled in that course  

### 📘 4️⃣ Get Lesson Progress for a Course
- Returns:
  - total lessons  
  - completed lessons  
  - percentage progress  

Example output:
```json
{
  "user_id": 1,
  "course_id": 5,
  "completed": 1,
  "total": 3,
  "progress": 33.33
}
```

---

# 📂 Project Structure (Assignment 3 Only)

```
assignment_fresher_3/
  app/
    __init__.py
    db.py
    crud.py
    schemas.py
    main.py
  requirements.txt
  test.db (auto-created)
  README_Assignment3.md
```

---

# 📦 Installation & Setup

### **1️⃣ Create & Activate Virtual Environment**
```
python -m venv venv
venv\Scripts\activate
```

### **2️⃣ Install Dependencies**
```
pip install -r requirements.txt
```

### **3️⃣ Start FastAPI Server**
```
python -m uvicorn app.main:app --reload --port 5000
```

Open Swagger UI:
```
http://127.0.0.1:5000/docs
```

---

# 🚀 API Endpoints — Assignment 3

---

## 📘 1️⃣ Add Lesson to Course
### **POST** `/courses/{course_id}/lessons`

#### Request Body:
```json
{
  "title": "Lesson Title",
  "position": 1
}
```

#### Response:
```json
{
  "id": 10,
  "course_id": 5,
  "title": "Lesson Title",
  "position": 1
}
```

---

## 📘 2️⃣ Get Lessons for a Course
### **GET** `/courses/{course_id}/lessons`

#### Example Response:
```json
[
  { "id": 10, "title": "Intro", "position": 1 },
  { "id": 11, "title": "Basics", "position": 2 }
]
```

---

## 📘 3️⃣ Mark Lesson as Completed
### **POST** `/lessons/{lesson_id}/complete`

#### Request Body:
```json
{
  "user_id": 1
}
```

#### Success:
```json
{ "message": "completed" }
```

#### Already Completed:
```json
{ "message": "already_completed" }
```

#### Not Enrolled:
```json
{ "detail": "User not enrolled in course" }
```

---

## 📘 4️⃣ Get Lesson Progress
### **GET** `/users/{user_id}/courses/{course_id}/progress`

#### Example:
```json
{
  "user_id": 1,
  "course_id": 5,
  "completed": 2,
  "total": 5,
  "progress": 40.0
}
```

---

# 🛠 Database Tables (Assignment 3)

| Table | Description |
|--------|-------------|
| **lessons** | Stores lessons for each course |
| **enrollments** | Ensures user is enrolled |
| **lesson_completions** | Tracks which lessons user completed |
| **users** | Required for user validation |
| **courses** | Required for course validation |

---

# 🧪 Sample Testing Flow (Recommended)

### 1️⃣ Add lessons to course 5
```
POST /courses/5/lessons
{ "title": "Intro", "position": 1 }

POST /courses/5/lessons
{ "title": "Advanced", "position": 2 }
```

### 2️⃣ Enroll user to course
```
POST /courses/5/enroll
{ "user_id": 1 }
```

### 3️⃣ Complete a lesson
```
POST /lessons/10/complete
{ "user_id": 1 }
```

### 4️⃣ Check progress
```
GET /users/1/courses/5/progress
```

---

# ✔ Assignment 3 Requirements Satisfied

| Requirement | Status |
|------------|--------|
| Add lessons | ✔ Done |
| Get lessons | ✔ Done |
| Complete lesson | ✔ Done |
| Calculate progress | ✔ Done |
| Enrollment validation | ✔ Implemented |
| Proper DB models | ✔ Completed |
| FastAPI implementation | ✔ Completed |

---


