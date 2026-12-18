# ========================================
# IMPORTS AND INITIALIZATION
# ========================================

from flask import Flask, render_template
from datetime import date, datetime, timedelta

app = Flask(__name__)
today = date.today()

# ========================================
# DATA
# ========================================


course_data = [
    {
        "id": 1,
        "name": "Calculus I",
        "grade": 96,
        "credits": 4
    },
    {
        "id": 2,
        "name": "General Psychology",
        "grade": 93,
        "credits": 3
    },
    {
        "id": 3,
        "name": "Intro to Computer Science",
        "grade": 98,
        "credits": 3
    },
    {
        "id": 4,
        "name": "English Composition II",
        "grade": 88,
        "credits": 3
    },
    {
        "id": 5,
        "name": "World History",
        "grade": 92,
        "credits": 3
    }
]

academic_history = [
    {
        "name": "English Composition I",
        "grade": 94,
        "credits": 3,
        "semester": "Fall 2025"
    },
    {
        "name": "College Algebra",
        "grade": 87,
        "credits": 3,
        "semester": "Fall 2025"
    },
    {
        "name": "General Biology I",
        "grade": 92,
        "credits": 4,
        "semester": "Spring 2026"
    },
    {
        "name": "Introduction to Sociology",
        "grade": 78,
        "credits": 3,
        "semester": "Spring 2026"
    },
    {
        "name": "Public Speaking",
        "grade": 95,
        "credits": 3,
        "semester": "Spring 2026"
    },
    {
        "name": "Freshman Orientation",
        "grade": 100,
        "credits": 1,
        "semester": "Fall 2025"
    }
]

assignment_data = [
    {
        "name": "Problem Set 5",
        "course_id": 1,
        "due_date": date(2026, 12, 16),
        "completed": False
    },
    {
        "name": "Programming Project",
        "course_id": 3,
        "due_date": date(2026, 12, 22),
        "completed": False
    },
    {
        "name": "Research Essay",
        "course_id": 4,
        "due_date": date(2026, 12, 29),
        "completed": False
    }
]

reminder_data = [
    {
        "name": "Meet with Advisor",
        "due_date": date(2026, 12, 16),
        "completed": False
    },
    {
        "name": "Submit Scholarship Application",
        "due_date": date(2026, 12, 17),
        "completed": False,
    },
    {
        "name": "Attend Career Fair",
        "due_date": date(2026, 12, 17),
        "completed": False
    }
]

schedule_data = [
    {
        "course_id": 2,
        "days": [0, 2, 4],
        "start_time": "11:00 AM",
        "end_time": "11:50 AM",
        "location": "Tech 112"
    },
    {
        "course_id": 3,
        "days": [0, 2, 4],
        "start_time": "2:00 PM",
        "end_time": "2:50 PM",
        "location": "Humanities 103"
    },
    {
        "course_id": 4,
        "days": [1, 3],
        "start_time": "10:00 AM",
        "end_time": "11:15 AM",
        "location": "Humanities 205"
    },
    {
        "course_id": 1,
        "days": [0, 2, 4],
        "start_time": "9:00 AM",
        "end_time": "9:50 AM",
        "location": "Science 204"
    },
    {
        "course_id": 5,
        "days": [1, 3],
        "start_time": "1:00 PM",
        "end_time": "2:15 PM",
        "location": "Humanities 112"
    }
]

all_courses = academic_history + course_data

# ========================================
# HELPER FUNCTIONS
# ========================================

def build_course_lookup(course_data):
    lookup = {}
    for course in course_data:
        lookup[course["id"]] = course["name"]
    return lookup

def get_today_classes(schedule, today):
    today_classes = []
    for meeting in schedule:
        if today.weekday() in meeting["days"]:
                today_classes.append(meeting)
    today_classes.sort(
        key=lambda meeting: datetime.strptime(
            meeting["start_time"], "%I:%M %p"
        ).time()
    )
    return today_classes

upcoming_end = today + timedelta(days=7)

def get_upcoming_assignments(assignments, today):
    upcoming_end = today + timedelta(days=7)
    upcoming_assignments = []
    for assignment in assignment_data:
        if (
            not assignment["completed"]
            and assignment["due_date"] >= today
            and assignment["due_date"] <= upcoming_end
        ):
            upcoming_assignments.append(assignment)
    return upcoming_assignments

def get_grade_points(grade):
    if grade >= 90:
        return 4.0
    elif grade >= 80:
        return 3.0
    elif grade >= 70:
        return 2.0
    elif grade >= 60:
        return 1.0
    elif grade <= 59:
        return 0.0

def calculate_semester_gpa(courses):
    total_credits = 0
    total_quality_points = 0
    for course in courses:
        credits = course["credits"]
        grade_points = get_grade_points(course["grade"])
        quality_points = credits * grade_points
        total_credits += credits
        total_quality_points += quality_points
    if total_credits == 0:
        return 0.0
    semester_gpa = total_quality_points / total_credits
    return semester_gpa

def calculate_earned_credits(history):
    earned_credits = 0
    for course in history:
        if course["grade"] >= 60:
            earned_credits += course["credits"]
    return earned_credits

def calculate_current_credits(courses):
    current_credits = 0
    for course in courses:
        current_credits += course["credits"]
    return current_credits

# ========================================
# FLASK ROUTES
# ========================================

@app.route("/")
def dashboard():
    today = date.today()
    course_lookup = build_course_lookup(course_data)
    today_classes = get_today_classes(schedule_data, today)
    upcoming_assignments = get_upcoming_assignments(assignment_data, today)
    semester_gpa=calculate_semester_gpa(course_data)
    earned_credits=calculate_earned_credits(academic_history)
    current_credits= calculate_current_credits(course_data)
    cumulative_gpa = calculate_semester_gpa(all_courses)
    return render_template(
        "dashboard.html",
        username="Alex",
        course_lookup=course_lookup,
        courses=course_data,
        assignments=assignment_data,
        reminders=reminder_data,
        classes=schedule_data,
        today_date=today.strftime("%A, %B %d, %Y"),
        today_class=today_classes,
        upcoming_count=len(upcoming_assignments),
        upcoming_assignments=upcoming_assignments,
        semester_gpa=semester_gpa,
        earned_credits=earned_credits,
        current_credits=current_credits,
        cumulative_gpa=cumulative_gpa
    )

@app.route("/assignments")
def assignments():
    return render_template(
        "assignments.html", 
        assignments=assignment_data
        )
@app.route("/calendar")
def calendar():
    return render_template("calendar.html")
@app.route("/schedule")
def schedule():
    return render_template("schedule.html")
@app.route("/gpa")
def gpa():
    return render_template("gpa.html")
@app.route("/grades")
def grades():
    return render_template("grades.html")
@app.route("/courses")
def courses():
    return render_template(
        "courses.html", 
        courses=course_data
        )
@app.route("/settings")
def settings():
    return render_template("settings.html") 

# ========================================
# APPLICATION STARTUP
# ========================================

if __name__ == "__main__":
    app.run(debug=True, port=5005)
