def calculate_big_five(answers):
    """
    Calculates the Big Five personality scores based on a dictionary of answers.
    Input: A dictionary of answers {'q1': '5', 'q2': '1', ...}
    Output: Dictionary of Big Five scores (Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism).
    
    Note: This is a simplified logic mapping questions 1-10 to the 5 traits.
    """
    # Simple logic mapping questions to traits (Example Logic)
    # 10 Questions total. 
    # Q1, Q6 -> Openness
    # Q2, Q7 -> Conscientiousness
    # Q3, Q8 -> Extraversion
    # Q4, Q9 -> Agreeableness
    # Q5, Q10 -> Neuroticism
    
    scores = {
        "openness": (int(answers.get('q1', 0)) + int(answers.get('q6', 0))) / 2,
        "conscientiousness": (int(answers.get('q2', 0)) + int(answers.get('q7', 0))) / 2,
        "extraversion": (int(answers.get('q3', 0)) + int(answers.get('q8', 0))) / 2,
        "agreeableness": (int(answers.get('q4', 0)) + int(answers.get('q9', 0))) / 2,
        "neuroticism": (int(answers.get('q5', 0)) + int(answers.get('q10', 0))) / 2,
    }
    
    return scores