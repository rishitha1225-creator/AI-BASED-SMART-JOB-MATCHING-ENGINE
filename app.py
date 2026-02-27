import sys
import os
import csv
from flask import Flask, render_template, request

# ---------------- PATH FIX ---------------- #
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_PATH)

from preprocessing.resume_parser import extract_skills_from_text
from matching.salary_matcher import predict_expected_salary
from model.similarity_model import final_match_score

# ---------------- APP INIT ---------------- #
app = Flask(__name__)

DATA_DIR = os.path.join(BASE_PATH, "data")
CANDIDATE_CSV = os.path.join(DATA_DIR, "candidates.csv")
JOBS_CSV = os.path.join(DATA_DIR, "jobs.csv")

os.makedirs(DATA_DIR, exist_ok=True)

# =================================================
#                     HOME
# =================================================
@app.route("/")
def home():
    # Home page: choose Job Seeker or Recruiter
    return render_template("home.html")


# =================================================
#                 JOB SEEKER FLOW
# =================================================
@app.route("/candidate")
def candidate_login():
    return render_template("login_candidate.html")


@app.route("/candidate-form", methods=["POST"])
def candidate_form():
    return render_template("candidate_form.html")


@app.route("/candidate-results", methods=["POST"])
def candidate_results():
    name = request.form["name"]
    location = request.form["location"]
    resume = request.files["resume"]

    # Read resume
    resume_text = resume.read().decode("utf-8", errors="ignore")

    # -------- AI Processing -------- #
    skills = extract_skills_from_text(resume_text)

    # Predict salary (base salary assumed)
    expected_salary = predict_expected_salary(skills, 300000)

    # -------- Save Candidate -------- #
    file_exists = os.path.exists(CANDIDATE_CSV)
    with open(CANDIDATE_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["name", "skills", "location", "expected_salary"])
        writer.writerow([
            name,
            ",".join(skills),
            location,
            expected_salary
        ])

    # -------- Match Jobs -------- #
    results = []

    if os.path.exists(JOBS_CSV):
        with open(JOBS_CSV, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for job in reader:
                job_data = {
                    "required_skills": job["skills"],
                    "location": job["location"],
                    "max_salary": int(job["offered_salary"])
                }

                candidate_data = {
                    "skills": ",".join(skills),
                    "location": location,
                    "expected_salary": expected_salary
                }

                score = final_match_score(candidate_data, job_data)

                results.append({
                    "title": job["job_title"],
                    "location": job["location"],
                    "salary": job["offered_salary"],
                    "score": round(score, 2)
                })

    results.sort(key=lambda x: x["score"], reverse=True)
    return render_template("results.html", results=results)


# =================================================
#                 RECRUITER FLOW
# =================================================
@app.route("/recruiter")
def recruiter_login():
    return render_template("login_recruiter.html")


@app.route("/recruiter-dashboard", methods=["POST"])
def recruiter_dashboard():
    job = {
        "required_skills": request.form["skills"],
        "location": request.form["location"],
        "max_salary": int(request.form["salary"])
    }

    results = []

    if not os.path.exists(CANDIDATE_CSV):
        return render_template("recruiter_dashboard.html", results=[])

    with open(CANDIDATE_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:

            # -------- SAFE SALARY PARSING -------- #
            salary_text = row.get("expected_salary", "")
            if not salary_text:
                expected_salary = 0
            else:
                salary_digits = "".join(ch for ch in str(salary_text) if ch.isdigit())
                expected_salary = int(salary_digits) if salary_digits else 0

            candidate = {
                "skills": row["skills"],
                "location": row["location"],
                "expected_salary": expected_salary
            }

            score = final_match_score(candidate, job)

            results.append({
                "name": row["name"],
                "skills": row["skills"],
                "location": row["location"],
                "salary": expected_salary,
                "score": round(score, 2)
            })

    results.sort(key=lambda x: x["score"], reverse=True)
    return render_template("recruiter_dashboard.html", results=results)


# =================================================
#                     RUN
# =================================================
if __name__ == "__main__":
    app.run(debug=True)