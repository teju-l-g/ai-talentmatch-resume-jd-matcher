import pandas as pd

# ---------- Step 1: Load all CSV files ----------
people = pd.read_csv("Dataset/01_people.csv")
abilities = pd.read_csv("Dataset/02_abilities.csv")
education = pd.read_csv("Dataset/03_education.csv")
experience = pd.read_csv("Dataset/04_experience.csv")
person_skills = pd.read_csv("Dataset/05_person_skills.csv")
skills = pd.read_csv("Dataset/06_skills.csv")

print("✅ CSV files loaded successfully!\n")

# ---------- Step 2: Print shapes ----------
print("people shape      :", people.shape)
print("abilities shape   :", abilities.shape)
print("education shape   :", education.shape)
print("experience shape  :", experience.shape)
print("person_skills sh. :", person_skills.shape)
print("skills shape      :", skills.shape)

# ---------- Step 3: Show first few rows & columns ----------
print("\n--- people columns ---")
print(people.columns)
print(people.head(), "\n")

print("--- abilities columns ---")
print(abilities.columns)
print(abilities.head(), "\n")

print("--- education columns ---")
print(education.columns)
print(education.head(), "\n")

print("--- experience columns ---")
print(experience.columns)
print(experience.head(), "\n")

print("--- person_skills columns ---")
print(person_skills.columns)
print(person_skills.head(), "\n")

print("--- skills columns ---")
print(skills.columns)
print(skills.head(), "\n")
