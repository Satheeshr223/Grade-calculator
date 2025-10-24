# app.py
# Student Grade Calculator - Flask Web Version
# Stores results in an in-memory list and appends to results.txt

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory list to store student records for the running session
students_results = []

def calculate_grade(marks):
    """
    Return (grade, comment) based on marks (float or int).
    """
    marks = float(marks)
    if marks >= 90:
        return "A+", "Excellent performance!"
    elif marks >= 80:
        return "A", "Great job! Keep it up."
    elif marks >= 70:
        return "B", "Good work, but you can do even better."
    elif marks >= 60:
        return "C", "Fair effort, try to improve."
    elif marks >= 50:
        return "D", "You passed, but need to work harder."
    else:
        return "F", "Fail. You need to study more."

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        marks = request.form.get("marks", "").strip()

        # Input validation
        if not name or marks == "":
            error = "Please provide both name and marks."
            return render_template("index.html", error=error, students=students_results)

        try:
            marks_value = float(marks)
            if marks_value < 0 or marks_value > 100:
                raise ValueError("Marks out of range")
        except ValueError:
            error = "Marks must be a number between 0 and 100."
            return render_template("index.html", error=error, students=students_results)

        # Compute grade and comment
        grade, comment = calculate_grade(marks_value)

        # Create record and store in list
        record = {
            "name": name,
            "marks": marks_value,
            "grade": grade,
            "comment": comment
        }
        students_results.append(record)

        # Append to results.txt for persistence
        try:
            with open("results.txt", "a", encoding="utf-8") as f:
                f.write(f"Name: {name}\nMarks: {marks_value}\nGrade: {grade}\nComment: {comment}\n")
                f.write("--------------------------\n")
        except Exception:
            # If file writing fails, ignore but continue — list still holds the data
            pass

        # Post-redirect-get pattern to prevent duplicate form resubmission
        return redirect(url_for("index"))

    # GET request: show form and current in-memory list
    return render_template("index.html", students=students_results, error=error)

if __name__ == "__main__":
    # debug=True for development; set to False in production
    app.run(debug=True)
