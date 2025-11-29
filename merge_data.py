import pandas as pd

# ---------- Load CSV Dataset -----------
people = pd.read_csv("Dataset/01_people.csv")
abilities = pd.read_csv("Dataset/02_abilities.csv")
education = pd.read_csv("Dataset/03_education.csv")
experience = pd.read_csv("Dataset/04_experience.csv")
person_skills = pd.read_csv("Dataset/05_person_skills.csv")
skills = pd.read_csv("Dataset/06_skills.csv")

print("🔄 Merging dataset ...")

# Convert skills to lowercase for uniformity
person_skills['skill'] = person_skills['skill'].str.lower()
skills['skill'] = skills['skill'].str.lower()

# Group skills per person into a single text list
skills_grouped = (
    person_skills.groupby("person_id")["skill"]
    .apply(list)
    .reset_index()
    .rename(columns={"skill": "skills_list"})
)

# Group experience into one string per candidate
experience_grouped = (
    experience.groupby("person_id")[["title", "firm", "start_date", "end_date"]]
    .apply(lambda df: df.to_dict(orient="records"))
    .reset_index()
    .rename(columns={0: "experience_details"})
)

# Group education per person
education_grouped = (
    education.groupby("person_id")[["institution", "program", "start_date", "location"]]
    .apply(lambda df: df.to_dict(orient="records"))
    .reset_index()
    .rename(columns={0: "education_details"})
)

# Group abilities per person
abilities_grouped = (
    abilities.groupby("person_id")["ability"]
    .apply(list)
    .reset_index()
    .rename(columns={"ability": "ability_list"})
)

# Merge all into one dataset
resume_df = people.merge(skills_grouped, on="person_id", how="left")\
                  .merge(education_grouped, on="person_id", how="left")\
                  .merge(experience_grouped, on="person_id", how="left")\
                  .merge(abilities_grouped, on="person_id", how="left")

# Fill missing empty values
resume_df = resume_df.fillna("Not available")

print("✅ Resume dataset created successfully!")
print("\nFinal Columns:", resume_df.columns.tolist())
print("\nSample Data:\n", resume_df.head(3))

# Save final dataset
resume_df.to_csv("merged_resume_dataset.csv", index=False)
print("\n📁 File saved as merged_resume_dataset.csv")
