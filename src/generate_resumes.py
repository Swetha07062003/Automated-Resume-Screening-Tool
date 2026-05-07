import os
import random

os.makedirs("resumes", exist_ok=True)

names = ["Amit", "Sneha", "Rahul", "Priya", "Kiran", "Anjali"]

skills_pool = [
    ["Python", "SQL", "Machine Learning"],
    ["Java", "Spring Boot", "MySQL"],
    ["HTML", "CSS", "JavaScript"],
    ["C++", "Data Structures", "Algorithms"],
    ["Python", "Pandas", "Data Analysis"],
]

projects = [
    "Built a machine learning model for prediction",
    "Developed a web application using modern frameworks",
    "Worked on data analysis and visualization",
    "Implemented REST APIs",
    "Designed automation scripts"
]

for name in names:
    skills = random.choice(skills_pool)
    exp = random.randint(0, 5)
    project = random.choice(projects)

    content = f"""
Name: {name}

Summary:
Enthusiastic software engineer with {exp} years of experience.

Skills:
{", ".join(skills)}

Projects:
- {project}

Experience:
Worked on real-world applications using {", ".join(skills)}

Education:
B.Tech in Computer Science
"""

    with open(f"resumes/{name}_resume.txt", "w", encoding="utf-8") as f:
        f.write(content.strip())

print("✅ Improved resumes generated!")