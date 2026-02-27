# matching/location_matcher.py

def location_match_score(candidate_location, job_location):
    """
    Returns 1 if location matches, else 0
    """
    if candidate_location.strip().lower() == job_location.strip().lower():
        return 1.0
    return 0.0