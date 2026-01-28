
# 🤖 AI-Powered Resume Matcher & Batch Processor

*(Place an image here showing a high-level flowchart: PDFs -> NLTK & Gemini -> Ensemble Scorer -> Final Report)*

## 📋 Overview

This tool automates the technical screening process by evaluating large volumes of resumes against a specific Job Description (JD). It goes beyond simple keyword matching by using a **Hybrid Scoring System** that combines deterministic keyword analysis (NLTK) with semantic understanding and reasoning (Google Gemini AI).

The current version features a robust **Batch Processing** capability and a newly implemented **Deterministic AI Rubric** to ensure consistent, evidence-based scoring.

## ✨ Key Features

* **🔄 Batch Processing:** Point the tool at a folder, and it will automatically identify and process all `.pdf` resumes inside.
* **⚖️ Hybrid Ensemble Scoring:** The final score is a weighted average: **30% NLTK (Keyword "Hard Skills") + 70% AI (Semantic "Soft Skills" & Impact).**
* **📏 Deterministic AI Rubric:** The AI uses a strict, pre-defined scoring scorecard to reduce variance and ensure every candidate is graded against the same standard.
* **🧠 Structured Insights:** Returns specific, evidence-based Strengths and Weaknesses for each candidate, not just a number.

---

## 🧠 How It Works: The Scoring Logic

### 1. The Deterministic AI Rubric (New!)

To solve the issue of LLM variance (where the same resume gets different scores), we implemented a strict **Chain-of-Thought Rubric**. The AI does not "guess" a score. It must calculate points across three specific buckets based on evidence.

*(Place an image here visualizing the score breakdown, like three buckets adding up to 100)*

The current prompt enforces the following 100-point scale for the **70% AI weighting**:

| Category Bucket | Points | Evidence Required |
| --- | --- | --- |
| **Technical Proficiency** | **40 pts** | Advanced usage of core stack (e.g., Python, SQL) and emerging tech (e.g., GenAI/LLMs). |
| **Execution & Impact** | **30 pts** | Quantifiable metrics (e.g., "improved efficiency by 20%") and end-to-end product delivery. |
| **Strategic & Culture Fit** | **30 pts** | Experience in high-intensity/startup environments and translating complex needs (e.g., shop-floor to product requirements). |

The AI calculates these three sub-scores *first*, sums them up, and only then provides the final `ai_score`.

### 2. The Ensemble Calculation

Once the AI provides its score (e.g., 85/100) and NLTK provides its keyword score (e.g., 60/100), the final score is calculated mathematically:

---

## 🚀 Usage Guide (Batch Processing)

This tool is designed to handle folders containing multiple resumes.

### Prerequisites

1. Ensure you have your Google Gemini API Key ready.
2. Install dependencies: `pip install -r requirements.txt`

### Running the Tool

1. Organize your resumes (PDF format) into a single folder.
2. Run the main script inside your terminal:
```bash
python main.py

```


3. Follow the on-screen prompts:
* Enter the path to your resume folder.
* Paste the full text of the Job Description.


4. The script will iterate through every file, perform the hybrid analysis, and print a ranked summary table at the end.

*(Place a screenshot here of your actual terminal showing the final "BATCH ANALYSIS SUMMARY" table with rankings)*

---

## 📂 Project Structure

```
├── main.py                  # The "Director" script that handles user input and the batch loop.
├── pdf_text.py              # Handles loading PDFs from single files or entire directories.
├── nlp_pre_processing.py    # Cleans and tokenizes text for NLTK analysis.
├── vectorization_similarity.py # Calculates the NLTK keyword match score (30% weight).
├── ai_matcher.py            # Interfaces with Gemini using the strict Rubric Prompt (70% weight).
└── ensemble_scorer.py       # The mathematician that combines the two scores into the final result.

```
