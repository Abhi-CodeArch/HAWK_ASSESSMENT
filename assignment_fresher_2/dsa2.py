users = {1: "Abhishek", 2: "Rahul"}
courses = {101: "Python Basics"}

enrollments = {(1, 101), (2, 101)}

ratings = []

def add_rating(user_id, course_id, rating, review):
    if (user_id, course_id) not in enrollments:
        return "Not enrolled"
    ratings.append({
        "user_id": user_id,
        "course_id": course_id,
        "rating": rating,
        "review": review
    })
    return "Rating added"

def get_course_ratings(course_id):
    course_ratings = []
    for r in ratings:
        if r["course_id"] == course_id:
            course_ratings.append(r)
    return course_ratings

def get_average_rating(course_id):
    total = 0
    count = 0
    for r in ratings:
        if r["course_id"] == course_id:
            total += r["rating"]
            count += 1
    if count == 0:
        return 0
    return round(total / count, 2)

print(add_rating(1, 101, 4.5, "Good course"))
print(add_rating(2, 101, 4.0, "Nice content"))
print(get_course_ratings(101))
print(get_average_rating(101))