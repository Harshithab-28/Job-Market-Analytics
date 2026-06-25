import pdfplumber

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

print("\nSkills Found:")
for skill in found_skills:
    print("-", skill)

missing_skills = list(set(skills) - set(found_skills))

print("\nMissing Skills:")
for skill in missing_skills:
    print("-", skill)

match_score = (len(found_skills) / len(skills)) * 100

print(f"\nMatch Score: {match_score:.2f}%")