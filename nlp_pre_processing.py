# import spacy
# import pdf_text
# # Load the English NLP model
# nlp = spacy.load("en_core_web_sm")
# # text=pdf_text.extract_text_from_pdf("Resume_Prasidham_Sinha (1).pdf")
# def preprocess_text(text):
#     doc = nlp(text.lower())
#     # Extract tokens that aren't punctuation or common stop words
#     tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]
#     return " ".join(tokens)
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# One-time downloads
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('punkt_tab')

def preprocess_text(text):
    lemmatizer = WordNetLemmatizer()
    stop_words = set(stopwords.words('english'))

    # Tokenize and remove punctuation/stopwords
    tokens = word_tokenize(text.lower())
    cleaned_tokens = [
        lemmatizer.lemmatize(token)
        for token in tokens
        if token.isalnum() and token not in stop_words
    ]
    return " ".join(cleaned_tokens)