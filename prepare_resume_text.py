import pandas as pd
import ast

# Load merged dataset
df = pd.read_csv("merged_resume_dataset.csv")

# Convert list-like strings to lists if needed
def safe_eval(x):
    try:
        return ast.literal_eval(x) if isinstance(x, str) and (x.startswith("[") or x.startswith("{")) else x
    except:
        return x

df["skills_list"] = df["skills_list"].apply(safe_eval)
df["education_details"] = df["education_details"].apply(safe_eval)
df["experience_details"] = df["experience_details"].apply(safe_eval)
df["ability_list"] = df["ability_list"].apply(safe_eval)

# ---- Build final resume text for each candidate ----
def build_resume_text(row):
    text = f"Name: {row['name']}\n"

    text += "\nSkills:\n"
    if isinstance(row["skills_list"], list):
        text += ", ".join(row["skills_list"])
    else:
        text += str(row["skills_list"])

    text += "\n\nAbilities:\n"
    if isinstance(row["ability_list"], list):
        text += ", ".join(row["ability_list"])
    else:
        text += str(row["ability_list"])

    text += "\n\nEducation:\n"
    if isinstance(row["education_details"], list):
        for e in row["education_details"]:
            text += f"{e.get('program', '')} at {e.get('institution', '')}, {e.get('start_date', '')}\n"
    else:
        text += "Not available\n"

    text += "\nExperience:\n"
    if isinstance(row["experience_details"], list):
        for exp in row["experience_details"]:
            text += f"{exp.get('title','')} at {exp.get('firm','')} ({exp.get('start_date','')} - {exp.get('end_date','')})\n"
    else:
        text += "Not available\n"

    return text.strip()

df["resume_text"] = df.apply(build_resume_text, axis=1)

df.to_csv("prepared_resume_dataset.csv", index=False)
print("✔ Resume text generated & saved as prepared_resume_dataset.csv")

print("\nExample resume text:\n")
print(df["resume_text"].iloc[0][:1000])  # preview first candidate
