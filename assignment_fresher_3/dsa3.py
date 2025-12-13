users = {1: "Abhishek"}
courses = {101: "Python"}

lessons = {}
enrollments = set()
lesson_completions = set()

def enroll_user(user_id, course_id):
    enrollments.add((user_id, course_id))

def add_lesson(course_id, lesson_id, title):
    if course_id not in lessons:
        lessons[course_id] = []
    lessons[course_id].append({
        "lesson_id": lesson_id,
        "title": title
    })

def get_lessons(course_id):
    return lessons.get(course_id, [])

def complete_lesson(user_id, course_id, lesson_id):
    if (user_id, course_id) not in enrollments:
        return "Not enrolled"
    lesson_completions.add((user_id, lesson_id))
    return "Completed"

def get_progress(user_id, course_id):
    total = len(lessons.get(course_id, []))
    if total == 0:
        return 0
    completed = 0
    for l in lessons.get(course_id, []):
        if (user_id, l["lesson_id"]) in lesson_completions:
            completed += 1
    return round((completed / total) * 100, 2)

enroll_user(1, 101)

add_lesson(101, 1, "Intro")
add_lesson(101, 2, "Basics")
add_lesson(101, 3, "Advanced")

print(get_lessons(101))
print(complete_lesson(1, 101, 1))
print(complete_lesson(1, 101, 2))
print(get_progress(1, 101))