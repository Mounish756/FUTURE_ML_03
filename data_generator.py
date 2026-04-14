import os
import json

# Sample Resumes and Job Descriptions
resumes = [
    {
        "name": "Alice Johnson",
        "description": "Experienced Data Scientist with a focus on machine learning and natural language processing. Proficient in Python, SQL, and TensorFlow. 5 years of experience in building recommendation systems.",
        "skills": ["Python", "Machine Learning", "NLP", "TensorFlow", "SQL", "Deep Learning"]
    },
    {
        "name": "Bob Smith",
        "description": "Full Stack Developer proficient in React, Node.js, and Java. Skilled in database management with MongoDB and AWS cloud services. Passionate about building scalable web applications.",
        "skills": ["React", "Node.js", "Java", "MongoDB", "AWS", "Docker", "JavaScript"]
    },
    {
        "name": "Charlie Brown",
        "description": "Data Analyst with expertise in data visualization and statistical analysis. Proficient in R, Tableau, and Excel. Strong background in marketing analytics.",
        "skills": ["R", "Tableau", "Excel", "Data Visualization", "Statistics", "SQL"]
    },
    {
        "name": "Dana White",
        "description": "Machine Learning Engineer specialized in computer vision and Pytorch. Experienced in deploying models on edge devices. Strong knowledge of Python and C++.",
        "skills": ["Machine Learning", "Computer Vision", "Pytorch", "Python", "C++", "Edge Computing"]
    },
    {
        "name": "Edward Green",
        "description": "DevOps Engineer with 4 years of experience in CI/CD pipelines, Kubernetes, and Terraform. Expert in automating infrastructure on Azure.",
        "skills": ["DevOps", "CI/CD", "Kubernetes", "Terraform", "Azure", "Docker", "Linux"]
    }
]

job_description = {
    "role": "Senior Machine Learning Engineer",
    "description": "We are looking for a Senior Machine Learning Engineer to join our team. The ideal candidate should have strong experience in Python, Machine Learning, and NLP. Experience with TensorFlow or Pytorch is required. Knowledge of SQL and cloud platforms (AWS/Azure) is a plus.",
    "required_skills": ["Python", "Machine Learning", "NLP", "TensorFlow", "Pytorch", "SQL"]
}

def generate_data():
    os.makedirs("data/resumes", exist_ok=True)
    os.makedirs("data/jd", exist_ok=True)

    # Save resumes
    for resume in resumes:
        filename = f"data/resumes/{resume['name'].replace(' ', '_').lower()}.txt"
        with open(filename, "w") as f:
            f.write(f"Name: {resume['name']}\n")
            f.write(f"Description: {resume['description']}\n")
            f.write(f"Skills: {', '.join(resume['skills'])}\n")
    
    # Save JD
    with open("data/jd/ml_engineer.json", "w") as f:
        json.dump(job_description, f, indent=4)

    print("Sample data generated in 'data/' directory.")

if __name__ == "__main__":
    generate_data()
