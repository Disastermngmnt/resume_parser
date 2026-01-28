import pdf_text
import vectorization_similarity
import nltk
nltk.download('punkt_tab')
# 1. Define your inputs
resume_path = "Resume_Prasidham_Sinha (1).pdf"
job_description = """Associate Product Manager (B2B SaaS - HRMS Focus)
Company Overview
We are a high-growth B2B SaaS startup seeking a results-oriented Associate Product Manager to bridge the gap between business strategy and technical execution in our Human Resource Management System (HRMS) product modules (p. 1). The ideal candidate will leverage modern technologies like GenAI, SQL, and Python to drive product outcomes and operational efficiency within cross-functional teams (p. 1).
Key Responsibilities
Agile Leadership & Product Delivery
Facilitate Scrum ceremonies (Standups, Planning, Retro) for multiple cross-functional squads (p. 1).
Direct the end-to-end delivery of key product modules, from requirement scoping to deployment (p. 1).
Manage collaboration across engineering, design, and business teams to ensure successful product outcomes (p. 1).
GenAI & Technical Product Innovation
Spearhead the integration of AI/GenAI-driven features within the HRMS platform (p. 1).
Leverage Python and NLP (Natural Language Processing) to develop features that improve efficiency and accuracy in areas like candidate-job matching (p. 1).
Design high-fidelity wireframes in Figma and interactive prototypes using HTML/CSS/JS to validate features with enterprise clients and minimize engineering rework (p. 1).
Data Engineering & Analytics
Own the analytics charter for employee lifecycle and payroll modules, building and maintaining interactive dashboards in Power BI or Tableau (p. 1).
Author and optimize complex SQL workflows, stored procedures, and data pipelines to improve system performance and reduce latency (pp. 1-2).
Utilize data analysis to inform product decisions, identify bottlenecks, and drive automation strategies (p. 2).
Strategic & Operational Management
Document comprehensive data dictionaries and mapping rules for system migrations, ensuring data integrity (p. 2).
Perform market research and competitive analysis to identify user needs and market gaps.
Create support and training documentation for both internal and external users.
Required Qualifications & Skills
Education: Bachelor’s degree in Technology, Computer Science, Business, or a related field (p. 3).
Experience: 2+ years of experience in product management, project operations, or a related analytics role (p. 1).
Technical Skills:
Data: Advanced SQL, Python (Pandas, NumPy, Scikit-learn), Excel (p. 3).
Visualization: Power BI, Tableau, Looker Studio (p. 3).
Product/Design: Jira, Confluence, Figma, Agile/Scrum Management, A/B Testing (p. 3).
Development: HTML, CSS, JavaScript, GenAI (LLMs, RAG) (p. 3).
Soft Skills: Strong analytical and problem-solving skills, excellent communication, and the ability to collaborate effectively with cross-functional teams."""


def run_pipeline():
    # 2. Extract text from the PDF
    print("Extracting text from resume...")
    resume_raw = pdf_text.extract_text_from_pdf(resume_path)

    # 3. Calculate compatibility using your scoring engine
    print("Calculating compatibility score...")
    results = vectorization_similarity.get_compatibility_score(resume_raw, job_description)

    # 4. Output the final report
    print("\n--- Final Analysis ---")
    print(f"Overall Match: {results['overall_score']}%")
    print(f"Experience: {results['experience_found']}")
    print(f"Top Skills Matched: {', '.join(results['matched_skills'])}")


if __name__ == "__main__":
    run_pipeline()