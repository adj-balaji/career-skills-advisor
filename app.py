# app.py
import streamlit as st
import pandas as pd
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import spacy

# -------------------------------
# 1) Sample dataset (50 rows approx)
# -------------------------------
data = [
    {"title": "Data Scientist", "description": "Analyze data, build ML models, Python, SQL, statistics."},
    {"title": "Web Developer", "description": "Build websites using HTML, CSS, JavaScript, React, backend APIs."},
    {"title": "Mobile App Developer", "description": "Develop Android/iOS apps, Flutter, Kotlin, Swift, Firebase."},
    {"title": "Cloud Engineer", "description": "Deploy and manage applications on AWS, GCP, Azure, Docker, Kubernetes."},
    {"title": "AI/ML Engineer", "description": "Train AI/ML models, Python, TensorFlow, PyTorch, data pipelines."},
    {"title": "Cybersecurity Analyst", "description": "Monitor threats, penetration testing, firewalls, network security."},
    {"title": "Database Administrator", "description": "Manage databases, SQL, indexing, backups, optimization."},
    {"title": "UI/UX Designer", "description": "Design user interfaces, Figma, Adobe XD, wireframes, usability testing."},
    {"title": "Business Analyst", "description": "Analyze requirements, create reports, SQL, Excel, stakeholder communication."},
    {"title": "DevOps Engineer", "description": "CI/CD pipelines, Docker, Kubernetes, Jenkins, cloud deployments."},
    {"title": "Game Developer", "description": "Unity, Unreal Engine, C#, 3D graphics, gameplay programming."},
    {"title": "Network Engineer", "description": "Networking, routers, switches, protocols, Cisco, troubleshooting."},
    {"title": "Data Analyst", "description": "Excel, SQL, Power BI, Tableau, data visualization, reporting."},
    {"title": "System Administrator", "description": "Linux, Windows servers, shell scripting, virtualization."},
    {"title": "AI Research Intern", "description": "Work on NLP, CV, generative AI, Python, research papers."},
    {"title": "Digital Marketer", "description": "SEO, SEM, social media marketing, Google Analytics, content writing."},
    {"title": "Financial Analyst", "description": "Financial modeling, Excel, Power BI, forecasting, reports."},
    {"title": "Robotics Engineer", "description": "Build robots, sensors, actuators, control systems, C++."},
    {"title": "Product Manager", "description": "Plan product features, Agile, roadmap, communication, leadership."},
    {"title": "Content Writer", "description": "Creative writing, SEO, blogs, articles, grammar, storytelling."},
    # you can add more rows as needed...
]
jobs = pd.DataFrame(data)

# -------------------------------
# 2) Setup embeddings & FAISS index
# -------------------------------
@st.cache_resource
def load_model_and_index():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    docs = (jobs['title'] + ". " + jobs['description']).tolist()
    embeddings = model.encode(docs, convert_to_numpy=True)
    faiss.normalize_L2(embeddings)
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    return model, index

model, index = load_model_and_index()

# -------------------------------
# 3) Simple skill extractor (keywords)
# -------------------------------
nlp = spacy.load("en_core_web_sm")

def extract_skills(text):
    doc = nlp(text.lower())
    tokens = [t.lemma_ for t in doc if t.pos_ in ["NOUN","PROPN"] and len(t) > 2]
    return list(set(tokens))

# -------------------------------
# 4) Recommendation function
# -------------------------------
def recommend_jobs(user_text, top_k=5):
    query_vec = model.encode([user_text], convert_to_numpy=True)
    faiss.normalize_L2(query_vec)
    D, I = index.search(query_vec, top_k)
    skills = extract_skills(user_text)
    results = []
    for score, idx in zip(D[0], I[0]):
        job = jobs.iloc[idx]
        results.append({
            "title": job['title'],
            "description": job['description'],
            "score": float(score),
            "roadmap": [
                f"Month 1: Learn fundamentals related to {job['title']}.",
                f"Month 2: Build a project using {job['title']} tools/skills.",
                f"Month 3: Apply for internships or contribute to open-source."
            ]
        })
    return skills, results

# -------------------------------
# 5) Streamlit UI
# -------------------------------
st.set_page_config(page_title="Career & Skills Advisor", layout="wide")
st.title("🎯 Personalized Career & Skills Advisor")
st.markdown("Enter your skills, background, or resume text below:")

user_text = st.text_area("Paste your details:", height=200)

if st.button("Get Career Suggestions"):
    if not user_text.strip():
        st.warning("Please enter something!")
    else:
        skills, results = recommend_jobs(user_text, top_k=5)
        st.subheader("✅ Detected Skills")
        st.write(skills)

        st.subheader("📌 Recommended Career Roles")
        for r in results:
            st.markdown(f"### {r['title']} (Score: {r['score']:.2f})")
            st.write(r['description'])
            st.markdown("**Suggested Roadmap:**")
            for step in r['roadmap']:
                st.write("-", step)
            st.divider()
