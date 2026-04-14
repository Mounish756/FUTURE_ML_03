import pandas as pd
import matplotlib.pyplot as plt
import json
import os
from utils import clean_text, extract_skills, calculate_similarity, score_candidate

def generate_table_png():
    # Load data
    with open('data/jd/ml_engineer.json', 'r') as f:
        jd_data = json.load(f)
    jd_required_skills = jd_data['required_skills']
    
    resume_dir = 'data/resumes'
    resumes = []
    for filename in os.listdir(resume_dir):
        if filename.endswith('.txt'):
            with open(os.path.join(resume_dir, filename), 'r') as f:
                resumes.append({'filename': filename, 'content': f.read()})

    results = []
    for r in resumes:
        cleaned = clean_text(r['content'])
        extracted = extract_skills(r['content'])
        sim_score = calculate_similarity(cleaned, clean_text(jd_data['description']))
        match_score, missing = score_candidate(extracted, jd_required_skills)
        rank_score = (sim_score * 40) + (match_score * 0.6)
        results.append({
            'Candidate': r['filename'].replace('.txt', '').replace('_', ' ').title(),
            'Rank Score': round(rank_score, 2),
            'Match %': match_score,
            'Missing Skills': ', '.join(missing) if missing else 'None'
        })

    df = pd.DataFrame(results).sort_values(by='Rank Score', ascending=False)

    # Render Table as PNG
    fig, ax = plt.subplots(figsize=(14, 4))
    ax.axis('off')
    
    # Create the table
    table = ax.table(cellText=df.values, 
                    colLabels=df.columns, 
                    cellLoc='center', 
                    loc='center',
                    colColours=['#40466e']*len(df.columns))
    
    # Styling
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.8)
    
    # Header styling
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(weight='bold', color='white')
        
    plt.title('Final Candidate Ranking & Gap Analysis', fontsize=16, pad=20, fontweight='bold')
    plt.tight_layout()
    plt.savefig('ranking_table_output.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Generated: ranking_table_output.png")

if __name__ == "__main__":
    generate_table_png()
