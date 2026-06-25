import pdfplumber
import pandas as pd

skills = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Machine Learning"
]

pdf_path = "../resumes/resume.pdf"

text = ""

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted

found_skills = []

for skill in skills:
    if skill.lower() in text.lower():
        found_skills.append(skill)

report = []

for skill in skills:
    report.append({
        "Skill": skill,
        "Market Demand": "High",
        "Present In Resume": "Yes" if skill in found_skills else "No",
        "Recommendation": "Already Acquired" if skill in found_skills else "Learn This Skill"
    })

df = pd.DataFrame(report)

match_score = round((len(found_skills) / len(skills)) * 100, 2)

df.to_csv("../reports/recommendation_report.csv", index=False)

print("\n========== RESUME ANALYSIS ==========")
print(f"Match Score: {match_score}%")

print("\nSkills Found:")
for s in found_skills:
    print("-", s)

print("\nRecommended Skills:")
for s in skills:
    if s not in found_skills:
        print("-", s)

print("\nReport Saved Successfully!")