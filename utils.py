import re
import spacy
from spacy.pipeline import EntityRuler
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except:
    import os
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def setup_skill_extractor():
    """
    Initializes a spaCy custom EntityRuler to extract technical skills.
    This component matches specific keywords and multi-word phrases (e.g., 'Machine Learning')
    to ensure high precision in skill detection.
    """
    if "entity_ruler" not in nlp.pipe_names:
        ruler = nlp.add_pipe("entity_ruler", before="ner")
    else:
        ruler = nlp.get_pipe("entity_ruler")
    
    # Generic technical skill list
    skills = [
        "Python", "Java", "C++", "JavaScript", "SQL", "R", "TensorFlow", "Pytorch",
        "NLP", "Machine Learning", "Deep Learning", "Computer Vision", "AWS", "Azure",
        "Docker", "Kubernetes", "React", "Node.js", "MongoDB", "Tableau", "Excel",
        "Data Visualization", "Statistics", "CI/CD", "Terraform", "Linux", "R", "Git"
    ]
    
    patterns = [{"label": "SKILL", "pattern": [{"LOWER": skill.lower()}]} for skill in skills]
    
    # Custom multi-word skill patterns for higher accuracy
    multi_word_skills = [
        ("Machine Learning", "machine learning"),
        ("Deep Learning", "deep learning"),
        ("Data Visualization", "data visualization"),
        ("Natural Language Processing", "nlp"),
        ("Full Stack", "full stack"),
        ("Big Data", "big data"),
        ("Cloud Computing", "cloud computing")
    ]
    
    for label, skill in multi_word_skills:
        patterns.append({"label": "SKILL", "pattern": [{"LOWER": part} for part in skill.split()]})
    
    ruler.add_patterns(patterns)

def clean_text(text):
    """
    Normalizes resume and JD text by removing URLs, hashtags, mentions,
    punctuations, and extra whitespace. Ensures the text is in a consistent
    lowercase format for the ML model.
    """
    text = re.sub(r'http\S+\s*', ' ', text)
    text = re.sub(r'RT|cc', ' ', text)
    text = re.sub(r'#\S+', '', text)
    text = re.sub(r'@\S+', '  ', text)
    text = re.sub(r'[%s]' % re.escape(r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""), ' ', text)
    text = re.sub(r'[^\x00-\x7f]', r' ', text) 
    text = re.sub(r'\s+', ' ', text)
    return text.strip().lower()

def extract_skills(text):
    """
    Uses the spaCy NLP model to identify and collect all predefined 
    technical skills within the provided text.
    """
    doc = nlp(text)
    skills = set([ent.text.title() for ent in doc.ents if ent.label_ == "SKILL"])
    return list(skills)

def calculate_similarity(resume_text, jd_text):
    """
    Calculates the semantic similarity between the resume content and the 
    job description using TF-IDF vectorization and Cosine Similarity.
    
    This measures how well the 'language' and 'context' of the resume 
    aligns with the job requirements.
    """
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return similarity[0][0]

def score_candidate(resume_skills, jd_required_skills):
    """
    Determines the quantitative 'Skill Match %' by comparing 
    extracted resume skills against the job's mandatory skills.
    
    Returns:
    - match_score: percentage of required skills found.
    - missing_skills: a list of skills the candidate lacks.
    """
    if not jd_required_skills:
        return 0, []
    
    resume_skills_set = set([s.lower() for s in resume_skills])
    jd_skills_set = set([s.lower() for s in jd_required_skills])
    
    matched_skills = resume_skills_set.intersection(jd_skills_set)
    missing_skills = jd_skills_set - resume_skills_set
    
    score = (len(matched_skills) / len(jd_skills_set)) * 100
    return round(score, 2), list(missing_skills)

# Initialize skill extractor on import
setup_skill_extractor()
