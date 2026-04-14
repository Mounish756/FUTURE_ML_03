import nbformat as nbf

def create_notebook():
    nb = nbf.v4.new_notebook()

    # Introduction
    text_intro = nbf.v4.new_markdown_cell("""# 🎯 AI-Powered Resume Screening & Ranking System

This system provides a data-driven approach to talent acquisition. It evaluates candidates based on a **Hybrid Scoring Model** that combines semantic context with technical skill matching.

### 🧠 How It Works
1. **Semantic Similarity (40%)**: Uses TF-IDF and Cosine Similarity to understand the 'vibe' and 'context' of a resume.
2. **Quantitative Skill Match (60%)**: A direct comparison of the required technical skills against those extracted from the resume.

### 🏆 Why the Ranking Matters
- **Top Candidates** are those who not only have the right keywords but whose career descriptions align semantically with the role's expectations.
- **Skill Gaps** are explicitly identified to help HR prioritize training or interview topics.
""")

    # Imports
    code_imports = nbf.v4.new_code_cell("""import os
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils import clean_text, extract_skills, calculate_similarity, score_candidate

# Professional styling
plt.style.use('ggplot')
sns.set_palette("viridis")
""")

    # Load Data
    code_load_data = nbf.v4.new_code_cell("""# Load Job Requirements
with open('data/jd/ml_engineer.json', 'r') as f:
    jd_data = json.load(f)

jd_text = jd_data['description']
jd_required_skills = jd_data['required_skills']

print(f"Target Role: {jd_data['role']}")
print(f"Mandatory Skills: {', '.join(jd_required_skills)}")

# Load Resumes
resume_dir = 'data/resumes'
resumes = []
for filename in os.listdir(resume_dir):
    if filename.endswith('.txt'):
        with open(os.path.join(resume_dir, filename), 'r') as f:
            resumes.append({'filename': filename, 'content': f.read()})
""")

    # Processing Logic
    code_processing = nbf.v4.new_code_cell("""results = []

for resume in resumes:
    raw_text = resume['content']
    cleaned_text = clean_text(raw_text)
    
    # NLP Extraction
    extracted = extract_skills(raw_text)
    
    # 1. Semantic Score (0.0 to 1.0)
    sim_score = calculate_similarity(cleaned_text, clean_text(jd_text))
    
    # 2. Skill Match Score (0 to 100)
    match_score, missing = score_candidate(extracted, jd_required_skills)
    
    # 3. Aggregated Professional Rank
    rank_score = (sim_score * 40) + (match_score * 0.6)
    
    results.append({
        'Candidate': resume['filename'].replace('.txt', '').replace('_', ' ').title(),
        'Extracted Skills': ', '.join(extracted),
        'Similarity Score': round(sim_score * 100, 2),
        'Skill Match %': match_score,
        'Rank Score': round(rank_score, 2),
        'Missing Skills': missing
    })

df = pd.DataFrame(results).sort_values(by='Rank Score', ascending=False)
df[['Candidate', 'Rank Score', 'Skill Match %', 'Similarity Score']]
""")

    # Visualization
    code_viz = nbf.v4.new_code_cell("""# Visualization of Recruitment Pipeline
plt.figure(figsize=(12, 6))
sns.barplot(data=df, x='Rank Score', y='Candidate', hue='Candidate', legend=False)
plt.title('Talent Pipeline: Candidate Professional Ranking', fontsize=15)
plt.xlabel('Aggregated Rank Score (Weighted Hybrid Model)')
plt.show()
""")

    # Skill Gap Summary
    text_gap = nbf.v4.new_markdown_cell("""## 🔍 Skill Gap & Candidate Insights

The following analysis highlights specific areas of improvement or missing competencies for each candidate.
""")
    
    code_gap = nbf.v4.new_code_cell("""for index, row in df.iterrows():
    print(f"👤 Candidate: {row['Candidate']}")
    print(f"   Score: {row['Rank Score']}/100")
    if not row['Missing Skills']:
        print("   ✅ Full Skill Match!")
    else:
        print(f"   ❌ Missing Skills: {', '.join(row['Missing Skills'])}")
    print("-" * 50)
""")

    nb['cells'] = [text_intro, code_imports, code_load_data, code_processing, code_viz, text_gap, code_gap]

    with open('resume_screen_rank.ipynb', 'w', encoding='utf-8') as f:
        nbf.write(nb, f)

    print("Notebook 'resume_screen_rank.ipynb' created.")

if __name__ == "__main__":
    create_notebook()
