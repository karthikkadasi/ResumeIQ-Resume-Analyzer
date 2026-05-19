from flask import Flask, render_template, request
import numpy as np

app = Flask(__name__)

# Required skills database
job_skills = {
    "Python Developer": [
        "python",
        "flask",
        "numpy",
        "api",
        "sql"
    ],

    "Data Analyst": [
        "python",
        "excel",
        "pandas",
        "sql",
        "power bi"
    ],

    "AI Engineer": [
        "python",
        "machine learning",
        "numpy",
        "deep learning",
        "tensorflow"
    ]
}


def analyze_resume(resume_text, selected_role):

    resume_text = resume_text.lower()

    required_skills = job_skills[selected_role]

    matched_skills = []

    missing_skills = []

    for skill in required_skills:

        if skill in resume_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Score calculation using NumPy
    score = np.round(
        (len(matched_skills) / len(required_skills)) * 100
    )

    # AI-style feedback
    if score >= 80:
        feedback = "Excellent resume for this role."
    elif score >= 50:
        feedback = "Good resume but needs improvement."
    else:
        feedback = "Resume needs more relevant skills."

    return score, matched_skills, missing_skills, feedback


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        resume_text = request.form["resume"]

        selected_role = request.form["role"]

        score, matched, missing, feedback = analyze_resume(
            resume_text,
            selected_role
        )

        result = {
            "score": score,
            "matched": matched,
            "missing": missing,
            "feedback": feedback
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)