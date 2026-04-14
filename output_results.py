import pandas as pd
import json
import os
from utils import clean_text, extract_skills, calculate_similarity, score_candidate

def display_results():
    # Load Job Description
    with open('data/jd/ml_engineer.json', 'r') as f:
        jd_data = json.load(f)
    
    jd_text = jd_data['description']
    jd_required_skills = jd_data['required_skills']
    
    # Load Resumes
    resume_dir = 'data/resumes'
    resumes = []
    for filename in os.listdir(resume_dir):
        if filename.endswith('.txt'):
            with open(os.path.join(resume_dir, filename), 'r') as f:
                resumes.append({
                    'filename': filename,
                    'content': f.read()
                })
    
    # Calculate Results
    results = []
    for r in resumes:
        cleaned_resume = clean_text(r['content'])
        extracted = extract_skills(r['content'])
        
        # Calculate Similarity
        sim_score = calculate_similarity(cleaned_resume, clean_text(jd_text))
        
        # Calculate Skill Match Score
        match_score, missing = score_candidate(extracted, jd_required_skills)
        
        # Final Ranking Score (Weighted: 40% Similarity, 60% Skill Match)
        rank_score = (sim_score * 40) + (match_score * 0.6)
        
        results.append({
            'Candidate': r['filename'].replace('.txt', '').replace('_', ' ').title(),
            'Extracted Skills': ', '.join(extracted[:3]) + '...', # truncated for display
            'Rank Score': round(rank_score, 2),
            'Match %': match_score,
            'Missing Skills': ', '.join(missing)
        })
    
    df = pd.DataFrame(results).sort_values(by='Rank Score', ascending=False)
    
    # Save to CSV
    output_file = 'ranking_results.csv'
    df.to_csv(output_file, index=False)
    
    print("\n" + "="*80)
    print("RESUME SCREENING & RANKING OUTPUT")
    print("="*80)
    print(f"Role: {jd_data['role']}")
    print(f"Required Skills: {', '.join(jd_required_skills)}")
    print("-"*80)
    print(df[['Candidate', 'Rank Score', 'Match %', 'Missing Skills']].to_string(index=False))
    print("="*80)
    print(f"Results saved to: {output_file}")
    print("="*80 + "\n")

if __name__ == "__main__":
    display_results()
