def extract_skills_from_text(text):
    """
    Very simple skill extractor
    """

    known_skills = [
        "python", "java", "sql", "html", "css",
        "javascript", "machine learning", "flask", "django"
    ]

    text = text.lower()
    found_skills = []

    for skill in known_skills:
        if skill in text:
            found_skills.append(skill)

    return found_skills