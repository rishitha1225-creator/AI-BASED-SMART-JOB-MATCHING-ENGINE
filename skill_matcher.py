def skill_match_score(candidate_skills, job_skills):
    candidate_set = set(candidate_skills.lower().split(","))
    job_set = set(job_skills.lower().split(","))

    matched = candidate_set.intersection(job_set)

    if not job_set:
        return 0.0

    return len(matched) / len(job_set)