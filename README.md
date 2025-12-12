# Combined README — Assignment 1, Assignment 2 & Assignment 3  
### FastAPI • SQLite • SQLAlchemy • E‑Learning Backend System

This single README covers **all three assignments**:

- **Assignment 1 — Enrollment + Lesson Completion + Progress**
- **Assignment 2 — Ratings & Reviews System**
- **Assignment 3 — Lessons Management (Add, List, Complete, Progress)**
- **Full Combined System Overview**

---

# 📘 Overview of Features Across All Assignments

### ✔ Assignment 1  
| Feature | Description |
|--------|-------------|
| Enroll user | User joins a course |
| Complete lesson | User marks lesson as completed |
| Get progress | Returns % of course completed |

---

### ✔ Assignment 2  
| Feature | Description |
|--------|-------------|
| Post rating | User gives rating & review |
| Get course ratings | Returns list + average rating |
| Validate enrollment | Only enrolled users may rate |

---

### ✔ Assignment 3  
| Feature | Description |
|--------|-------------|
| Add lessons | Create lessons for a course |
| Get lessons | Fetch ordered list of lessons |
| Lesson completion system | User must be enrolled |
| Get progress | Total lessons, completed lessons |

---

# 📂 Project Structure (Combined)

```
assignment_combined/
  app/
    __init__.py
    db.py
    crud.py
    schemas.py
    main.py
    seed.py
    check_db.py
  requirements.txt
  test.db
  README.md
```

---

# ⚙ Installation & Setup

### 1️⃣ Create & activate virtual environment
```
python -m venv venv
venv\Scripts\ctivate
```

### 2️⃣ Install dependencies
```
pip install -r requirements.txt
```

### 3️⃣ Run optional seed script (creates sample data)
```
python -m app.seed
```

### 4️⃣ Start FastAPI server
```
python -m uvicorn app.main:app --reload --port 5000
```

Open documentation:
```
http://127.0.0.1:5000/docs
```

---

# 🚀 Assignment‑Wise API Endpoints

---------------------------------------------
# 🟦 **Assignment 1 — Enrollment, Completion & Progress**

## 1️⃣ Enroll User  
**POST** `/courses/{course_id}/enroll`
```json
{ "user_id": 1 }
```

---

## 2️⃣ Complete Lesson  
**POST** `/lessons/{lesson_id}/complete`
```json
{ "user_id": 1 }
```

---

## 3️⃣ Get Progress  
**GET** `/users/{user_id}/courses/{course_id}/progress`

Example:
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

---------------------------------------------
# 🟩 **Assignment 2 — Ratings & Reviews**

## 1️⃣ Post Rating  
**POST** `/courses/{course_id}/rating`
```json
{
  "user_id": 1,
  "rating": 4.5,
  "review": "Nice course!"
}
```

---

## 2️⃣ Get All Ratings for a Course  
**GET** `/courses/{course_id}/rating`

Response:
```json
{
  "course_id": 5,
  "count": 2,
  "average": 4.25,
  "ratings": [...]
}
```

---

---------------------------------------------
# 🟧 **Assignment 3 — Lessons Management**

## 1️⃣ Add Lesson  
**POST** `/courses/{course_id}/lessons`
```json
{
  "title": "Intro",
  "position": 1
}
```

---

## 2️⃣ Get Lessons by Course  
**GET** `/courses/{course_id}/lessons`

---

## 3️⃣ Complete Lesson  
Same endpoint as Assignment 1  
```
POST /lessons/{lesson_id}/complete
```

---

## 4️⃣ Get Course Progress  
Same endpoint as Assignment 1  
```
GET /users/{user_id}/courses/{course_id}/progress
```

---

# 🗃 Database Schema (Combined)

### Tables used across assignments:
| Table | Purpose |
|--------|---------|
| users | User info |
| courses | Course data |
| lessons | Lesson metadata |
| enrollments | User ↔ Course |
| lesson_completions | Stores completed lessons |
| ratings | Stores ratings & reviews |

---

# 🧪 Suggested Testing Order (Full System)

### Step 1 — Add lessons  
```
POST /courses/5/lessons
```

### Step 2 — Enroll user  
```
POST /courses/5/enroll
```

### Step 3 — Complete lesson  
```
POST /lessons/10/complete
```

### Step 4 — Check progress  
```
GET /users/1/courses/5/progress
```

### Step 5 — Post rating  
```
POST /courses/5/rating
```

### Step 6 — Get ratings  
```
GET /courses/5/rating
```

---

# ✔️ Assignment Completion Summary

| Assignment | Status |
|-----------|--------|
| Assignment 1 | ✔ Fully completed |
| Assignment 2 | ✔ Fully completed |
| Assignment 3 | ✔ Fully completed |
| Combined backend | ✔ Successfully implemented |

---

