import pandas as pd

skills = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Machine Learning"
]

df = pd.read_csv(r"C:\Users\HARSHITHA\Music\clean_jobs.csv")

for skill in skills:
    df[skill] = df["description"].str.contains(
        skill,
        case=False,
        na=False
    )

df.to_csv(r"C:\Users\HARSHITHA\Music\clean_jobs.csv", index=False)

print("Done")