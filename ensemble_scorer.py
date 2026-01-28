import ai_matcher
import vectorization_similarity  # Assuming this is your NLTK scoring file


def calculate_final_score(resume_text, jd_text):
    # 1. Get NLTK Score (30% weight)
    # Ensure your vectorization_similarity has a function that returns a score
    nltk_results = vectorization_similarity.get_compatibility_score(resume_text, jd_text)
    nltk_score = nltk_results.get('overall_score', 0)

    # 2. Get Gemini Score (70% weight)
    ai_results = ai_matcher.get_ai_analysis(resume_text, jd_text)
    ai_score = ai_results.get('ai_score', 0)

    # 3. Final Weighted Calculation (Option B)
    final_score = (nltk_score * 0.3) + (ai_score * 0.7)

    return {
        "final_score": round(final_score, 2),
        "nltk_score": nltk_score,
        "ai_score": ai_score,
        "strengths": ai_results['strengths'],
        "weaknesses": ai_results['weaknesses'],
        "reasoning": ai_results['reasoning']
    }