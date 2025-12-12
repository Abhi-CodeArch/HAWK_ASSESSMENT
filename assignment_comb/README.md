# Combined FastAPI Assignments — Enrollments, Lessons, Progress & Ratings

This project is the combined implementation of **Assignment 1, Assignment 2, and Assignment 3**.  
It provides a clean FastAPI backend that supports:

## ✅ Features Included

### **Assignment 1**
- Enroll a user into a course  
- Complete lessons  
- Calculate lesson completion percentage (progress)

### **Assignment 2**
- Course Rating System  
  - Post a rating + review  
  - Get all ratings for a course  
  - Get average rating

### **Assignment 3**
- Add lessons to a course  
- Get all lessons for a course  
- Mark lessons as completed  
- Get lesson progress  
- Fully combined into one unified backend

---

# 📂 Project Structure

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
  README.md
```

---

# 📦 Installation

### **1️⃣ Create & activate virtual environment**
```
python -m venv venv
venv\Scripts\activate
```

### **2️⃣ Install dependencies**
```
pip install -r requirements.txt
```

### **3️⃣ Seed sample data**
```
python -m app.seed
```

### **4️⃣ Start server**
```
python -m uvicorn app.main:app --reload --port 5000
```

Swagger UI:
```
http://127.0.0.1:5000/docs
```

---

# 🚀 API Endpoints

## 1. Enroll a User  
POST `/courses/{course_id}/enroll`
```
{ "user_id": 1 }
```

## 2. Add Lesson  
POST `/courses/{course_id}/lessons`
```
{ "title": "Lesson Name", "position": 1 }
```

## 3. Get Lessons  
GET `/courses/{course_id}/lessons`

## 4. Complete Lesson  
POST `/lessons/{lesson_id}/complete`
```
{ "user_id": 1 }
```

## 5. Get Progress  
GET `/users/{user_id}/courses/{course_id}/progress`

## 6. Post Rating  
POST `/courses/{course_id}/rating`
```
{ "user_id":1, "rating":4.5, "review":"Good course" }
```

## 7. Get Ratings  
GET `/courses/{course_id}/rating`

---

# 🛠 Utility Script  
```
python check_db.py
```

---

# ✔ Requirements Satisfied

- Assignment 1 ✔  
- Assignment 2 ✔  
- Assignment 3 ✔  
- All endpoints implemented ✔  
- SQLite database fully managed ✔  
