# 🎯 Personalized Career & Skills Advisor

## 🚀 Overview

The **Personalized Career & Skills Advisor** is an AI-powered platform that helps students discover suitable career paths based on their skills, background, and interests.

It provides:

* Career recommendations
* Skill gap analysis
* Structured learning roadmap
* Free learning resources

---

## 🎯 Problem Statement

Students often struggle with:

* Choosing the right career path
* Understanding required skills
* Knowing what to learn next

Existing platforms only list jobs or courses but **do not guide students step-by-step**.

---

## 💡 Solution

This system:

1. Extracts skills from resume/input
2. Matches them with career roles
3. Identifies missing skills
4. Generates a **clear learning roadmap**
5. Recommends **free resources**

---

## 🔥 Unique Selling Points (USP)

* 🎮 Gamified career progression (levels, roadmap)
* 📊 Visual insights (skill gaps, roadmap graph)
* 💸 Completely free (uses open resources)
* ⚡ Fast similarity search using FAISS
* 🧠 AI-powered semantic matching (not keyword-based)

---

## ⚙️ Features

* ✅ Smart Skill Extraction (NLP using spaCy)
* ✅ Career Role Recommendation (Semantic similarity)
* ✅ Skill Gap Detection
* ✅ Step-by-Step Learning Roadmap
* ✅ Free Resource Suggestions
* ✅ Interactive Web App (Streamlit)

---

## 🧠 Tech Stack

### 🔹 Frontend

* Streamlit

### 🔹 AI / NLP

* spaCy (Skill extraction)
* Sentence Transformers (Hugging Face)
* FAISS (Similarity search)

### 🔹 Backend

* Python
* Pandas, NumPy

### 🔹 Deployment

* Google Cloud (Cloud Run / App Engine)

---

## 🏗️ Architecture

```id="arch1"
User Input (Resume / Skills)
        ↓
spaCy (Skill Extraction)
        ↓
Sentence Transformers (Embeddings)
        ↓
FAISS (Similarity Search)
        ↓
Career Role Matching
        ↓
Roadmap Generation + Resources
        ↓
Streamlit UI Output
```

---

## 📊 How It Works

1. User enters skills or resume
2. System extracts important keywords
3. Converts input into embeddings
4. Matches with job roles using FAISS
5. Returns:

   * Top career roles
   * Match scores
   * Learning roadmap

---

## ▶️ Installation

```bash id="run1"
git clone https://github.com/adj-balaji/career-skills-advisor.git
cd career-skills-advisor
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

---

## ▶️ Run the App

```bash id="run2"
streamlit run app.py
```

---

## 📁 Project Structure

```id="struct1"
Career-Skills-Advisor/
│
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── jobs_dataset.csv
```

---

## 📌 Example Output

* Detected Skills: `python, machine learning, data`
* Recommended Roles:

  * Data Scientist
  * ML Engineer
* Roadmap:

  * Month 1 → Learn fundamentals
  * Month 2 → Build projects
  * Month 3 → Apply for internships

---

## 🚀 Future Enhancements

* 📊 Skill radar charts
* 🌐 Real-time job integration (LinkedIn API)
* 🤖 AI chatbot (career mentor)
* 🎮 Gamification (badges, XP system)
* 📱 Mobile app version

---

## 👨‍💻 Author

**BALAJI A D J**
GitHub: https://github.com/adj-balaji

---

## 🏆 Hackathon Project

Built for: **Personalized Career & Skills Advisor Problem Statement**

---

## ⭐ Star this repo if you found it useful!
