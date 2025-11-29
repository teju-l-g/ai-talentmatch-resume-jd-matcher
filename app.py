import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

import streamlit as st
import pandas as pd
import PyPDF2
from sentence_transformers import SentenceTransformer, util

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI TalentMatch – Resume & JD Matcher",
    page_icon="🧠",
    layout="wide"
)

# ---------------- Small CSS Touch ----------------
st.markdown(
    """
    <style>
        .main-title {
            font-size: 32px;
            font-weight: 700;
            padding-bottom: 0.2rem;
        }
        .sub-title {
            font-size: 16px;
            color: #666666;
            padding-bottom: 1rem;
        }
        .score-box {
            padding: 1rem;
            border-radius: 10px;
            background-color: #F9FAFB;
            border: 1px solid #E5E7EB;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- Model ----------------
@st.cache_resource(show_spinner=True)
def load_model():
    return SentenceTransformer("paraphrase-MiniLM-L6-v2")

model = load_model()

# ---------------- Helpers ----------------
def extract_text_from_pdf(uploaded_file) -> str:
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text


def compute_similarity(jd_text: str, resume_text: str) -> float:
    jd_emb = model.encode(jd_text, convert_to_tensor=True)
    resume_emb = model.encode(resume_text, convert_to_tensor=True)
    return float(util.cos_sim(jd_emb, resume_emb).item())


def extract_skills(text: str, jd_text: str):
    SKILL_GROUPS = {
        "Programming Languages": ["python", "java", "c++", "c", "javascript", "typescript"],
        "Frameworks": ["django", "flask", "fastapi", "react", "node", "express"],
        "Databases": ["sql", "mysql", "postgresql", "mongodb", "sqlite"],
        "ML / Data / AI": ["machine learning", "deep learning", "ml", "nlp", "data analysis", "pandas", "numpy", "scikit"],
        "Cloud & DevOps": ["aws", "docker", "kubernetes", "linux", "devops", "azure", "gcp", "ci/cd"],
        "Web / APIs": ["rest api", "api integration", "jwt", "authentication", "graphql"],
        "Tools": ["git", "github", "postman", "jira", "docker-compose"]
    }

    text = text.lower()
    jd_words = jd_text.lower().split()

    found = {}
    missing = {}

    for category, skills in SKILL_GROUPS.items():
        detected = [s for s in skills if s in text]
        if detected:
            found[category] = detected

        required_missing = [s for s in skills if s in jd_words and s not in detected]
        if required_missing:
            missing[category] = required_missing

    return found, missing


def motivational_message(top_score: float) -> str:
    if top_score >= 80:
        return "🔥 **Fantastic!** Your profile strongly aligns with this job."
    elif top_score >= 60:
        return "💪 **You’re close!** A little upskilling can push you to the top."
    elif top_score >= 40:
        return "🌱 **Good base.** Build projects & keep learning consistently."
    else:
        return "✨ **Don’t worry — you’re growing.** Learn missing skills step by step."


# ---------------- UI ----------------
st.markdown('<div class="main-title">AI TalentMatch – Resume & JD Matcher</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Upload one or more resumes, paste a job description, and let the AI rank & review them.</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown("### 📝 Job Description")
    job_description = st.text_area(
        "Paste JD here",
        placeholder="Example: Looking for Python + Django + SQL developer...",
        height=180,
        label_visibility="collapsed"
    )

with col2:
    st.markdown("### 📁 Upload Resume(s)")
    uploaded_files = st.file_uploader(
        "Upload one or more resumes (PDF only)",
        type=["pdf"],
        accept_multiple_files=True
    )

st.markdown("---")

run_btn = st.button("🚀 Run Matching", type="primary")

if run_btn:
    if not job_description.strip():
        st.error("⚠ Please paste JD.")
    elif not uploaded_files:
        st.error("⚠ Upload at least one resume.")
    else:
        results, detailed_info = [], []

        with st.spinner("Analyzing resumes..."):
            for f in uploaded_files:
                try:
                    text = extract_text_from_pdf(f)
                    score = compute_similarity(job_description, text)
                    pct = round(score * 100, 2)

                    found, missing = extract_skills(text, job_description)

                    results.append({"Resume": f.name, "Match %": pct})
                    detailed_info.append({"name": f.name, "score": pct, "found": found, "missing": missing})

                except:
                    st.warning(f"❗ Error reading {f.name}")

        df = pd.DataFrame(results).sort_values(by="Match %", ascending=False).reset_index(drop=True)
        st.success("✅ Matching completed!")

        st.markdown("### 📊 Rank List")
        st.dataframe(df, use_container_width=True)

        st.markdown("---")
        best = detailed_info[0]  # top resume

        st.markdown(f"### 🏆 Best Match — **{best['name']}**")
        st.markdown('<div class="score-box">', unsafe_allow_html=True)
        st.markdown(f"**Match Score:** `{best['score']} %`")

        # 🔥 Skill View - FINAL INDENTED FORMAT
        st.markdown("### 🟢 Skills Found")
        for cat, skills in best["found"].items():
            st.write(f"🔸 **{cat}** → {', '.join(skills)}")

        st.markdown("### 🔴 Missing Skills (Based on JD)")
        if best["missing"]:
            for cat, skills in best["missing"].items():
                st.write(f"⚠ **{cat}** → {', '.join(skills)}")
        else:
            st.success("🎉 No missing skills — Great alignment!")

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        
        st.markdown(motivational_message(df['Match %'].max()))
        st.markdown(
    """
    - 📌 Treat this tool as **guidance**, not judgement.
    - 🎯 Pick 1–2 missing skills and make a small project this week.
    - 📂 Update your resume whenever you learn something new.
    - 🚶‍♀️ Consistency > perfection. Even 1% improvement daily is huge over time.
    """
)
