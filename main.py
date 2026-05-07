import os
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from PyPDF2 import PdfReader
from docx import Document

# =====================================================
# SKILL DICTIONARY
# =====================================================

SKILL_SET = [
    "python",
    "sql",
    "machine learning",
    "data analysis",
    "pandas",
    "numpy",
    "excel",
    "power bi",
    "communication",
    "problem solving"
]

# =====================================================
# TEXT EXTRACTION
# =====================================================

def extract_text(file_path):
    try:
        # PDF FILES
        if file_path.endswith(".pdf"):
            reader = PdfReader(file_path)
            text = ""

            for page in reader.pages:
                text += page.extract_text() or ""

            return text

        # DOCX FILES
        elif file_path.endswith(".docx"):
            doc = Document(file_path)
            return " ".join([para.text for para in doc.paragraphs])

        # TXT FILES
        elif file_path.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as file:
                return file.read()

    except Exception as e:
        print(f"❌ Error reading file {file_path}")
        print(e)
        return ""

# =====================================================
# TEXT CLEANING
# =====================================================

def clean_text(text):
    text = text.lower()

    # Remove symbols
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()

# =====================================================
# LOAD RESUMES
# =====================================================

def load_resumes(folder_path):
    resumes = []
    resume_names = []

    for file in os.listdir(folder_path):

        full_path = os.path.join(folder_path, file)

        if os.path.isfile(full_path):

            text = extract_text(full_path)

            cleaned_text = clean_text(text)

            if cleaned_text:
                resumes.append(cleaned_text)
                resume_names.append(file)

    return resume_names, resumes

# =====================================================
# EXPERIENCE EXTRACTION
# =====================================================

def extract_experience(text):

    # Example:
    # "3 years experience"

    match = re.search(r'(\d+)\s+years', text)

    if match:
        return int(match.group(1))

    return 0

# =====================================================
# SKILL MATCH SCORE
# =====================================================

def calculate_skill_match(resume_text, job_desc):

    job_skills = [
        skill for skill in SKILL_SET
        if skill in job_desc.lower()
    ]

    resume_skills = [
        skill for skill in SKILL_SET
        if skill in resume_text.lower()
    ]

    if len(job_skills) == 0:
        return 0

    matched = set(job_skills) & set(resume_skills)

    return len(matched) / len(job_skills)

# =====================================================
# MATCHED & MISSING SKILLS
# =====================================================

def get_skill_analysis(resume_text, job_desc):

    job_skills = [
        skill for skill in SKILL_SET
        if skill in job_desc.lower()
    ]

    resume_skills = [
        skill for skill in SKILL_SET
        if skill in resume_text.lower()
    ]

    matched = set(job_skills) & set(resume_skills)

    missing = set(job_skills) - set(resume_skills)

    return (
        ", ".join(sorted(matched)),
        ", ".join(sorted(missing))
    )

# =====================================================
# MAIN SCREENING FUNCTION
# =====================================================

def screen_resumes(job_desc, resume_folder):

    # LOAD RESUMES
    names, resumes = load_resumes(resume_folder)

    if not resumes:
        print("❌ No resumes found")
        return None

    # =================================================
    # TF-IDF VECTORIZATION
    # =================================================

    documents = [job_desc] + resumes

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(documents)

    similarity_scores = cosine_similarity(
        matrix[0:1],
        matrix[1:]
    ).flatten()

    # =================================================
    # SKILL SCORES
    # =================================================

    skill_scores = [
        calculate_skill_match(resume, job_desc)
        for resume in resumes
    ]

    # =================================================
    # EXPERIENCE SCORES
    # =================================================

    experience_scores = [
        extract_experience(resume)
        for resume in resumes
    ]

    # Normalize experience
    experience_scores = [
        min(exp / 5, 1)
        for exp in experience_scores
    ]

    # =================================================
    # FINAL SCORE
    # =================================================

    final_scores = (
        0.6 * similarity_scores +
        0.3 * pd.Series(skill_scores) +
        0.1 * pd.Series(experience_scores)
    )

    # =================================================
    # MATCHED / MISSING SKILLS
    # =================================================

    matched_skills = []
    missing_skills = []

    for resume in resumes:

        matched, missing = get_skill_analysis(
            resume,
            job_desc
        )

        matched_skills.append(matched)
        missing_skills.append(missing)

    # =================================================
    # CREATE RESULTS TABLE
    # =================================================

    results = pd.DataFrame({
        "Resume": names,
        "TFIDF_Score": similarity_scores,
        "Skill_Score": skill_scores,
        "Experience_Score": experience_scores,
        "Final_Score": final_scores,
        "Matched_Skills": matched_skills,
        "Missing_Skills": missing_skills
    })

    # =================================================
    # SORT RESULTS
    # =================================================

    results = results.sort_values(
        by="Final_Score",
        ascending=False
    )

    # =================================================
    # SHORTLIST DECISION
    # =================================================

    results["Status"] = results["Final_Score"].apply(
        lambda x: "Shortlisted" if x >= 0.40 else "Rejected"
    )

    # =================================================
    # REASON COLUMN
    # =================================================

    def get_reason(row):

        if row["Status"] == "Shortlisted":
            return (
                f"Good match with skills: "
                f"{row['Matched_Skills']}"
            )

        else:
            return (
                f"Missing important skills: "
                f"{row['Missing_Skills']}"
            )

    results["Reason"] = results.apply(
        get_reason,
        axis=1
    )

    # =================================================
    # SAVE OUTPUT
    # =================================================

    os.makedirs("outputs", exist_ok=True)

    results.to_csv(
        "outputs/results.csv",
        index=False
    )

    return results

# =====================================================
# RUN PROJECT
# =====================================================

if __name__ == "__main__":

    job_description = """
    Looking for a Python Developer with skills in:

    Python
    SQL
    Machine Learning
    Data Analysis
    Communication
    Problem Solving

    Minimum 2 years experience.
    """

    output = screen_resumes(
        job_description,
        "resumes"
    )

    # =================================================
    # DISPLAY RESULTS
    # =================================================

    if output is not None:

        print("\n📊 Resume Screening Results:\n")

        print(output)

        print("\n🏆 TOP 3 CANDIDATES:\n")

        print(
            output.head(3)[
                [
                    "Resume",
                    "Final_Score",
                    "Status"
                ]
            ]
        )

        print("\n✅ CSV report saved in outputs/results.csv")