import json
import os
from utils import clean_text, extract_skills, calculate_similarity, score_candidate

def verify():
    print("Verifying Resume Screening System...")
    
    # Load test data
    with open('data/jd/ml_engineer.json', 'r') as f:
        jd_data = json.load(f)
    
    jd_required_skills = jd_data['required_skills']
    jd_text = jd_data['description']
    
    test_resume_path = 'data/resumes/alice_johnson.txt'
    with open(test_resume_path, 'r') as f:
        resume_content = f.read()
    
    print(f"Testing with resume: {test_resume_path}")
    
    # Test cleaning
    cleaned = clean_text(resume_content)
    assert len(cleaned) > 0, "Cleaned text is empty"
    
    # Test skill extraction
    skills = extract_skills(resume_content)
    print(f"Extracted Skills: {skills}")
    assert len(skills) > 0, "No skills extracted"
    
    # Test scoring
    score, missing = score_candidate(skills, jd_required_skills)
    print(f"Skill Match Score: {score}%")
    print(f"Missing Skills: {missing}")
    
    # Test similarity
    sim = calculate_similarity(cleaned, clean_text(jd_text))
    print(f"Similarity Score: {sim:.4f}")
    assert sim > 0, "Similarity score is 0"
    
    print("\nVerification Successful!")

if __name__ == "__main__":
    verify()
