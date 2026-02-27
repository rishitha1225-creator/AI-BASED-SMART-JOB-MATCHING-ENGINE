# matching/salary_matcher.py

def predict_expected_salary(candidate_salary, job_salary):
    try:
        candidate_salary = int(candidate_salary)
        job_salary = int(job_salary)
    except:
        return 0.5   # default match if invalid salary

    if candidate_salary <= job_salary:
        return 1.0
    else:
        return job_salary / candidate_salary