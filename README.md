# AI-Powered Resume Screening & Ranking System

An intelligent recruitment tool designed to automate the initial screening process by ranking candidates based on their technical fit for a specific job role. Using advanced Natural Language Processing (NLP), the system extracts skills, matches them against job requirements, and identifies critical skill gaps.

## 🚀 Key Features

- **Automated Skill Extraction**: Uses `spaCy` and custom NER (Entity Named Recognition) to accurately identify 30+ technical skills.
- **Hybrid Scoring Engine**: Combines semantic similarity (TF-IDF + Cosine Similarity) with quantitative skill matching for a balanced evaluation.
- **Skill Gap Analysis**: Automatically identifies which required skills are missing from a candidate's profile.
- **Professional Ranking Dashboard**: Generates a clean, ranked candidate list with actionable insights for HR managers.

## 🧠 How It Works

### 1. Scoring Logic
Resumes are evaluated using a weighted formula:
- **60% Quantitative Skill Match**: Measures the direct overlap between the job requirements and the candidate's extracted skills.
- **40% Semantic Similarity**: Measures the overall "contextual fit" using TF-IDF vectorization and Cosine Similarity. This ensures that candidates with relevant experience but slightly different terminology are still discovered.

### 2. Candidate Selection (The "Why")
- **Top Candidates**: Rank higher because they possess the majority of the "Hard Skills" and their career description closely aligns with the job's context.
- **Lower Rankings**: Usually indicate a lack of core required skills or a profile that targets a different industry/role entirely.

### 3. Skill Gap Identification
The system compares the set of "Required Skills" from the Job Description against the "Extracted Skills" from the resume. For each candidate, it explicitly lists the missing competencies, allowing recruiters to make informed decisions about training or further interviewing.

## 🛠️ Tech Stack
- **NLP**: [spaCy](https://spacy.io/) (EntityRuler for custom skills)
- **ML/Stat**: [scikit-learn](https://scikit-learn.org/) (TF-IDF, Cosine Similarity)
- **Data**: Pandas, JSON
- **Interface**: Jupyter Notebook

## 📂 Project Structure
- `utils.py`: The engine behind text parsing and scoring.
- `resume_screen_rank.ipynb`: Interactive dashboard for screening.
- `data_generator.py`: Generates representative sample data for demonstration.
- `ranking_results.csv`: Exportable data for integration with other HR systems.

## 🏃 Running the System
1. Install dependencies: `pip install -r requirements.txt`
2. Generate sample data: `python data_generator.py`
3. Run the ranking: `python output_results.py`
4. Open `resume_screen_rank.ipynb` for the full visual report.

---
*Created for HR-Tech Startups and Recruitment teams to streamline talent acquisition.*
