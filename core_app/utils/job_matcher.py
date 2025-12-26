import re

def calculate_match_score(resume_skills, job_description):
    """
    Calculates match score between candidate's skills and job description.
    Uses simple keyword matching - no external dependencies.
    
    Args:
        resume_skills: Comma-separated skills string from resume
        job_description: Job description text
    
    Returns: A percentage match (0.0 to 100.0).
    """
    if not resume_skills or not job_description:
        return 0.0
    
    # Parse skills from comma-separated string
    skills = [s.strip().lower() for s in resume_skills.split(',') if s.strip()]
    
    if not skills:
        return 0.0
    
    # Convert job description to lowercase for matching
    job_lower = job_description.lower()
    
    # Count how many skills appear in the job description
    matched_skills = 0
    for skill in skills:
        # Use word boundary matching
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, job_lower):
            matched_skills += 1
    
    # Calculate percentage
    match_percentage = (matched_skills / len(skills)) * 100
    
    return round(match_percentage, 2)