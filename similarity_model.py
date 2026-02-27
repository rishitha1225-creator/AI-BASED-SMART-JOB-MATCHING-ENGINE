def skill_match_score(candidate_skills, job_skills):
    c_skills = set(s.strip().lower() for s in candidate_skills.split(","))
    j_skills = set(s.strip().lower() for s in job_skills.split(","))

    if not j_skills:
        return 0

    matched = c_skills.intersection(j_skills)
    return len(matched) / len(j_skills)


def location_match_score(candidate_location, job_location):
    return 1 if candidate_location.lower() == job_location.lower() else 0


def salary_match_score(candidate_salary, job_salary):
    if candidate_salary <= job_salary:
        return 1
    diff = candidate_salary - job_salary
    return max(0, 1 - (diff / job_salary))


def final_match_score(candidate, job):
    skill_score = skill_match_score(
        candidate["skills"],
        job["required_skills"]
    )

    location_score = location_match_score(
        candidate["location"],
        job["location"]
    )

    salary_score = salary_match_score(
        candidate["expected_salary"],
        job["max_salary"]
    )

    # ✅ PROPER WEIGHTS
    final_score = (
        0.6 * skill_score +
        0.25 * location_score +
        0.15 * salary_score
    )

    return round(final_score * 100, 2)