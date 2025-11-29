# AI TalentMatch – Resume & JD Matcher 🧠💼

## 1. Overview

**AI TalentMatch** is an AI-powered **Resume Screening Agent** that:

- Takes a **Job Description (JD)** as input  
- Allows uploading **one or more resumes (PDF)**  
- Computes a **match score (%)** between each resume and the JD using sentence embeddings  
- Extracts **skills found** and **missing skills** based on the JD  
- Shows a **ranked list of resumes** and a **detailed breakdown** for the best match  
- Gives a short **motivational suggestion** to guide the candidate

This project is built for the **AI Agent Development Challenge – Resume Screening Agent**.

---

## 2. Features

- 📂 **Multi-resume upload** – compare multiple candidates at once  
- 🧠 **Semantic similarity** using `sentence-transformers/paraphrase-MiniLM-L6-v2`  
- 📊 **Match score** for each resume (0–100%)  
- 🟢 **Skills Found** – grouped by:
  - Programming Languages  
  - Frameworks  
  - Databases  
  - ML / Data / AI  
  - Cloud & DevOps  
  - Web / APIs  
  - Tools  
- 🔴 **Missing Skills (Based on JD)** – highlights what is required but not present  
- 📈 **Ranking table + bar chart** of all resumes  
- 💬 **Motivational AI-style text** based on best match score  
- 🎨 Simple, clean **Streamlit UI**

---

## 3. Architecture

### 3.1 High-Level Flow

1. **User Interface (Streamlit)**
   - User pastes the **Job Description (JD)**.
   - User uploads one or more **PDF resumes**.

2. **Resume Text Extraction**
   - Each PDF is read using **PyPDF2**.
   - All text from all pages is extracted into a single string per resume.

3. **Embedding & Similarity**
   - JD text and each resume’s text are converted into vector embeddings using  
     **SentenceTransformer (`paraphrase-MiniLM-L6-v2`)**.
   - **Cosine similarity** is calculated to obtain a **match score**.

4. **Skill Extraction**
   - A curated dictionary of skill groups (Languages, Frameworks, Databases, Cloud, etc.) is used.
   - Resume text is scanned to detect skills actually present.
   - JD text is used to infer **required skills**.
   - Missing skills = required (from JD) but not found in resume.

5. **Result Display**
   - A **sorted table** of all resumes with their match percentage.
   - Detailed view of:
     - Skills found (grouped)
     - Missing skills (based on JD)
   - A motivational message + bullet-point guidance.

### 3.2 Component Blocks (for your diagram)

Use these boxes in your architecture diagram:

- **User**
  - Inputs JD
  - Uploads PDF resumes  

- **Streamlit UI**
  - Text area for JD
  - File uploader for resumes  

- **PDF Text Extractor (PyPDF2)**
  - Reads PDFs
  - Outputs plain text  

- **Embedding Model**
  - `SentenceTransformer("paraphrase-MiniLM-L6-v2")`
  - Converts JD + resume text to vectors  

- **Matching Engine**
  - Cosine similarity  
  - Outputs Match %  

- **Skill Extractor**
  - Rule-based keyword matching  
  - Groups: Languages, Frameworks, Databases, Cloud/DevOps, etc.  
  - Outputs “Found Skills” & “Missing Skills”  

- **Results Renderer (Streamlit)**
  - Rank list table
  - Bar chart
  - Detailed top resume view
  - Motivational message + tips

---

## 4. Tech Stack

- **Language**: Python 3.x  
- **Frontend / UI**: Streamlit  
- **AI / NLP**: SentenceTransformers (`paraphrase-MiniLM-L6-v2`)  
- **PDF Parsing**: PyPDF2  
- **Data Handling**: pandas  

### Main Python Libraries

- `streamlit`
- `sentence-transformers`
- `PyPDF2`
- `pandas`
- `torch` (as dependency of sentence-transformers)

---


