import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Ensure required resources are available
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger_eng')


def preprocess_text(text):
    """Cleans text for NLP analysis."""
    lemmatizer = WordNetLemmatizer()
    stop_words = set(stopwords.words('english'))
    tokens = word_tokenize(text.lower())
    return " ".join([
        lemmatizer.lemmatize(token)
        for token in tokens
        if token.isalnum() and token not in stop_words
    ])


def extract_years(text):
    """Finds the highest number associated with 'years' of experience."""
    pattern = r'(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*(?:\+)?\s*(?:years?|yrs?)'
    matches = re.findall(pattern, text.lower())
    word_to_num = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
                   'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10}
    nums = [int(m) if m.isdigit() else word_to_num.get(m, 0) for m in matches]
    return max(nums) if nums else 0


def get_compatibility_score(resume_raw, jd_raw):
    # 1. Preprocess
    clean_resume = preprocess_text(resume_raw)
    clean_jd = preprocess_text(jd_raw)

    # 2. Text Similarity (TF-IDF)
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([clean_resume, clean_jd])
    tfidf_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    # 3. Skill Matching
    jd_skills = auto_extract_skills(jd_raw)
    resume_skills = auto_extract_skills(resume_raw)
    matches = jd_skills.intersection(resume_skills)
    skill_score = len(matches) / len(jd_skills) if jd_skills else 0

    # 4. Experience Matching
    jd_years = extract_years(jd_raw)
    resume_years = extract_years(resume_raw)
    # 100% match if resume years >= jd years
    exp_score = 1.0 if resume_years >= jd_years else (resume_years / jd_years if jd_years > 0 else 1.0)

    # 5. Final Weighted Score
    # 40% Text Context, 40% Skills, 20% Experience
    final_score = (tfidf_score * 0.4) + (skill_score * 0.4) + (exp_score * 0.2)

    return {
        "overall_score": round(final_score * 100, 2),
        "matched_skills": list(matches)[:10],
        "experience_found": f"{resume_years} yrs (Required: {jd_years} yrs)"
    }


def auto_extract_skills(text):
    """Pulls nouns/proper nouns as potential keywords."""
    tokens = word_tokenize(text)
    tagged = nltk.pos_tag(tokens)
    return {word.lower() for word, tag in tagged if tag in ('NN', 'NNP')}
# import spacy
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
#
# # Load the medium model for semantic capabilities
# # Make sure to run: python -m spacy download en_core_web_md
# nlp = spacy.load("en_core_web_md")
#
#
# def auto_extract_skills(text):
#     """Automatically pulls potential skills (nouns/proper nouns) from text."""
#     doc = nlp(text.lower())
#     # We focus on Nouns and Proper Nouns as they usually represent tools/skills
#     keywords = {token.lemma_ for token in doc if token.pos_ in ("NOUN", "PROPN") and not token.is_stop}
#     return keywords
#
#
# def calculate_similarity(resume_text, jd_text):
#     """Your TF-IDF Similarity Logic."""
#     vectorizer = TfidfVectorizer()
#     tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
#     return cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
#
#
# def get_final_compatibility_score(resume_text, jd_text):
#     # 1. Automatic Extraction from JD
#     jd_skills = auto_extract_skills(jd_text)
#
#     # 2. Base TF-IDF Score (Keyword overlap)
#     tfidf_score = calculate_similarity(resume_text, jd_text)
#
#     # 3. Semantic Similarity (General Context/Meaning)
#     semantic_score = nlp(resume_text).similarity(nlp(jd_text))
#
#     # 4. Keyword Match Score (Specific Skill Presence)
#     resume_skills = auto_extract_skills(resume_text)
#     matches = jd_skills.intersection(resume_skills)
#     skill_score = len(matches) / len(jd_skills) if jd_skills else 0
#
#     # 5. Weighted Combination
#     # Giving higher weight to Semantic Fit and Specific Skills
#     final_score = (tfidf_score * 0.2) + (semantic_score * 0.4) + (skill_score * 0.4)
#
#     return {
#         "overall_compatibility": round(final_score * 100, 2),
#         "matched_skills": sorted(list(matches)),
#         "missing_skills": sorted(list(jd_skills - resume_skills))
#     }
#
# # Example Usage:
# # result = get_final_compatibility_score(cleaned_resume, cleaned_jd)
# # print(f"Score: {result['overall_compatibility']}%")