
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def dashboard():
    return render_template("dashboard.html", username="Alex")
@app.route("/assignments")
def assignments():
    return render_template("assignments.html")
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
    return render_template("courses.html")
@app.route("/settings")
def settings():
    return render_template("settings.html") 


if __name__ == "__main__":
    app.run(debug=True, port=5005)
