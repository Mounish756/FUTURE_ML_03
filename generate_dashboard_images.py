import os
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils import clean_text, extract_skills, calculate_similarity, score_candidate

# Initialize
plt.style.use('ggplot')
sns.set_palette("viridis")

def generate_dashboard():
    # Load Job Requirements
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
                resumes.append({'filename': filename, 'content': f.read()})

    results = []
    for resume in resumes:
        raw_text = resume['content']
        cleaned_text = clean_text(raw_text)
        extracted = extract_skills(raw_text)
        sim_score = calculate_similarity(cleaned_text, clean_text(jd_text))
        match_score, missing = score_candidate(extracted, jd_required_skills)
        rank_score = (sim_score * 40) + (match_score * 0.6)
        
        results.append({
            'Candidate': resume['filename'].replace('.txt', '').replace('_', ' ').title(),
            'Rank Score': round(rank_score, 2),
            'Match %': match_score,
            'Missing Skills': missing
        })

    df = pd.DataFrame(results).sort_values(by='Rank Score', ascending=False)

    # 1. Generate Ranking Chart
    plt.figure(figsize=(12, 7))
    sns.barplot(data=df, x='Rank Score', y='Candidate', hue='Candidate', palette='viridis', legend=False)
    plt.title('Talent Pipeline: Candidate Professional Ranking', fontsize=16, fontweight='bold')
    plt.xlabel('Aggregated Rank Score (Weighted Hybrid Model)', fontsize=12)
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('ranking_chart.png')
    plt.close()

    # 2. Generate Skill Coverage Heatmap
    # Create a binary matrix for skills
    all_req_skills = jd_required_skills
    coverage_data = []
    for r in resumes:
        extracted = extract_skills(r['content'])
        extracted_lower = [s.lower() for s in extracted]
        row = {'Candidate': r['filename'].replace('.txt', '').replace('_', ' ').title()}
        for s in all_req_skills:
            row[s] = 1 if s.lower() in extracted_lower else 0
        coverage_data.append(row)
    
    cdf = pd.DataFrame(coverage_data).set_index('Candidate')
    
    plt.figure(figsize=(12, 5))
    sns.heatmap(cdf, annot=True, cmap='YlGnBu', cbar=False)
    plt.title('Skill Coverage Matrix: Candidate vs requirements', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('skill_coverage.png')
    plt.close()

    print("Dashboard images generated: ranking_chart.png, skill_coverage.png")
    print(df[['Candidate', 'Rank Score', 'Match %']].to_string(index=False))

if __name__ == "__main__":
    generate_dashboard()
