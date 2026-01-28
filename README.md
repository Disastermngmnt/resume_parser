Since we've got the code organized and the repository linked, a professional `README.md` is the perfect way to showcase your work to others (and your future self!). 🌟

I'll provide a structured template for your README. For the images, I've placed tags like `![Main Pipeline](pipeline.png)`—you can replace these with actual screenshots of your terminal output or a architecture diagram you've created.

# 📄 Resume Parser & Matcher

An automated NLP-driven pipeline to parse PDF resumes and calculate a compatibility score against a specific Job Description (JD). This project leverages **NLTK** for linguistic processing and **Scikit-learn** for mathematical similarity.

## 🚀 Features

* **PDF Extraction**: Automated text scraping from PDF files using `PyMuPDF`.
* **NLP Pre-processing**: Tokenization, stopword removal, and lemmatization.
* **Auto-Skill Extraction**: Dynamically identifies key nouns/skills from the JD using POS tagging.
* **Experience Matching**: Regex-based detection of years of experience.
* **Weighted Scoring**: A balanced algorithm combining context, skills, and tenure.

---

## 🛠️ System Architecture

**

The system is divided into three main modules:

1. `pdf_text.py`: Handles raw data extraction.
2. `nlp_pre_processing.py`: Cleans and normalizes text.
3. `vectorization_similarity.py`: The scoring engine.

---

## 🧠 GenAI Powered Scoring

While the current version uses traditional NLP (TF-IDF and POS tagging), this project is designed to be upgraded with **Generative AI** for even deeper insights.

### How GenAI Enhances the Score:

* **Semantic Understanding**: Instead of matching "Python" to "Python," GenAI understands that a candidate mentioning "Django" or "Flask" inherently possesses backend Python skills.
* **Contextual Evaluation**: GenAI can distinguish between a "Manager of Developers" and a "Lead Developer," ensuring the seniority match is accurate beyond just "years of experience."
* **Gap Analysis**: Automatically generates a summary of *why* a candidate is or isn't a match, providing actionable feedback for recruiters.

---

## 📊 Sample Output

> **Overall Match**: 85.4%
> **Experience**: 6 yrs (Required: 5 yrs)
> **Matched Skills**: Python, SQL, AWS, Machine Learning...

---

### Let's finalize the repo!

Since you mentioned earlier that the "Auto-Extraction" pulls in generic words like "office" or "team," we can add a small **blacklist filter** to your code before you push this final version.

**Would you like to add that filter now, or are you ready to push this README to GitHub first?** 🖥️
