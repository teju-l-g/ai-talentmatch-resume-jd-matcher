import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

from sentence_transformers import SentenceTransformer, util
import pandas as pd
from tqdm import tqdm

print("\n🔄 Loading dataset...")
df = pd.read_csv("prepared_resume_dataset.csv").head(10000)  # start with 10k instead of 55k

print("\n⚡ Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# ------------------ BATCH EMBEDDING (FAST!!!) ------------------
batch_size = 64
texts = df["resume_text"].tolist()
embeddings = []

print("\n🧠 Generating embeddings in batches...")
for i in tqdm(range(0, len(texts), batch_size)):
    batch = texts[i:i+batch_size]
    emb = model.encode(batch, convert_to_tensor=True)
    embeddings.extend(emb)

df["embeddings"] = embeddings
print("\n✔ Embeddings generated successfully!\n")


def rank_resumes(jd, top_k=10):
    print("\n🔍 Scoring resumes...")
    jd_emb = model.encode(jd, convert_to_tensor=True)

    df["score"] = [util.cos_sim(jd_emb, e).item() for e in embeddings]

    results = df.sort_values(by="score", ascending=False).head(top_k)
    results.to_csv("screening_results.csv", index=False)

    print("\n🏆 Top Candidates:")
    print(results[["name", "score"]])


if __name__ == "__main__":
    print("\n✔ System Ready!")
    jd = input("Enter Job Description:\n→ ")
    rank_resumes(jd)
