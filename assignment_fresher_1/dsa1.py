users = {1: "Abhishek"}
courses = {101: "Python Basics"}

lessons = {
    101: [1, 2, 3, 4]
}

enrollments = set()
lesson_completions = set()

def enroll_user(user_id, course_id):
    if (user_id, course_id) in enrollments:
        return "Already enrolled"
    enrollments.add((user_id, course_id))
    return "Enrolled"

def complete_lesson(user_id, course_id, lesson_id):
    if (user_id, course_id) not in enrollments:
        return "Not enrolled"
    if lesson_id not in lessons.get(course_id, []):
        return "Invalid lesson"
    if (user_id, lesson_id) in lesson_completions:
        return "Already completed"
    lesson_completions.add((user_id, lesson_id))
    return "Completed"

def get_progress(user_id, course_id):
    if (user_id, course_id) not in enrollments:
        return 0
    total = len(lessons.get(course_id, []))
    if total == 0:
        return 0
    completed = 0
    for l in lessons[course_id]:
        if (user_id, l) in lesson_completions:
            completed += 1
    return round((completed / total) * 100, 2)

print(enroll_user(1, 101))
print(complete_lesson(1, 101, 1))
print(complete_lesson(1, 101, 2))
print(get_progress(1, 101))