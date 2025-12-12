# Assignment 2 — FastAPI Course Rating System

This project implements **Assignment 2**, extending the learning platform backend with a complete **Course Rating & Review system** using **FastAPI + SQLite + SQLAlchemy**.

Assignment 2 focuses entirely on:
- Allowing users to rate courses  
- Adding optional written reviews  
- Storing ratings in the database  
- Retrieving ratings  
- Calculating average ratings  

---

# ✅ Features Implemented

### ⭐ 1️⃣ Post a Rating for a Course  
A user can submit a rating (1–5 stars) and an optional review message.

### ⭐ 2️⃣ Get All Ratings for a Course  
Retrieve complete list of ratings with:
- user_id  
- rating  
- review  
- timestamp  

### ⭐ 3️⃣ Get Average Rating  
Each course shows:
- average rating  
- number of ratings  
- detailed rating list  

### ⭐ 4️⃣ Enrollment Check (Optional Feature)  
User must be enrolled before giving a rating  
→ This prevents unauthorized users from rating a course.

---

# 📂 Project Structure (Assignment 2 Only)

```
assignment_fresher_2/
  app/
    __init__.py
    db.py
    crud.py
    schemas.py
    main.py
  requirements.txt
  test.db (auto-created)
  README_Assignment2.md
```

---

# 📦 Installation Instructions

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
python -m uvicorn app.main:app --reload --port 8000
```

Open Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

# 🚀 API Endpoints — Assignment 2

---

## ⭐ 1️⃣ Post Rating  
### **POST** `/courses/{course_id}/rating`

### Request Body:
```json
{
  "user_id": 1,
  "rating": 4.5,
  "review": "Great course!"
}
```

### Example Successful Response:
```json
{
  "id": 1,
  "user_id": 1,
  "course_id": 5,
  "rating": 4.5,
  "review": "Great course!"
}
```

### Error Examples:
#### ❌ User not enrolled:
```json
{
  "detail": "User not enrolled, cannot rate"
}
```

#### ❌ Course not found:
```json
{
  "detail": "Course not found"
}
```

---

## ⭐ 2️⃣ Get Ratings  
### **GET** `/courses/{course_id}/rating`

### Example Response:
```json
{
  "course_id": 5,
  "count": 2,
  "average": 4.25,
  "ratings": [
    {
      "id": 1,
      "user_id": 1,
      "rating": 4.5,
      "review": "Great course",
      "rated_at": "2025-01-05 10:30:00"
    },
    {
      "id": 2,
      "user_id": 2,
      "rating": 4.0,
      "review": "Good content",
      "rated_at": "2025-01-05 10:32:00"
    }
  ]
}
```

---

# 🛠 Database Tables Used in Assignment 2

| Table | Purpose |
|--------|----------|
| **ratings** | Stores rating, review & timestamp |
| **users** | Used for user_id validation |
| **courses** | Ensures rating ties to valid course |
| **enrollments** | Verifies user enrollment (if enabled) |

### Rating table structure:
| Column        | Type     |
|---------------|----------|
| id            | Integer (PK) |
| user_id       | ForeignKey(users.id) |
| course_id     | ForeignKey(courses.id) |
| rating        | Float |
| review        | Text |
| rated_at      | DateTime |

---

# 🧪 Sample Testing Flow

### 1. Ensure user is enrolled  
```
POST /courses/5/enroll
Body: { "user_id": 1 }
```

### 2. Post a rating  
```
POST /courses/5/rating
{
  "user_id": 1,
  "rating": 4.5,
  "review": "Great explanation!"
}
```

### 3. Get ratings  
```
GET /courses/5/rating
```

---

# ✔ Assignment 2 Requirements Satisfied

| Requirement | Status |
|------------|---------|
| Submit course rating | ✔ Implemented |
| Submit review (optional) | ✔ Implemented |
| Validate user & course | ✔ Completed |
| Restrict rating to enrolled users | ✔ Implemented |
| Fetch all ratings | ✔ Implemented |
| Compute average rating | ✔ Done |
| SQLite + SQLAlchemy integration | ✔ Completed |

---


