import nltk
import spacy
from nltk.tokenize import word_tokenize
from nltk.corpus import wordnet
nltk.download('punkt_tab')
spacy.load('en_core_web_sm')

class NLPProcessor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        self.brands = ["toyota", "honda", "nissan"]
        self.intents = {
            "check_availability": ["available", "in stock", "have", "stock"],
            "price_inquiry": ["price", "cost", "how much"],
            "shop_info": ["location", "address", "where", "hours"],
            "order_request": ["order", "buy", "purchase"]
        }

    def get_intent(self, query):
        """Identify the intent of the query."""
        tokens = word_tokenize(query.lower())
        for intent, keywords in self.intents.items():
            if any(keyword in tokens for keyword in keywords):
                return intent
        return "general"

    def extract_entities(self, query):
        """Extract brand and part name from query."""
        doc = self.nlp(query)
        brand = None
        part_name = None

        for token in doc:
            token_text = token.text.lower()
            if token_text in self.brands:
                brand = token_text.capitalize()
            elif token.pos_ in ["NOUN", "PROPN"] and token_text not in self.brands:
                part_name = token_text if not part_name else f"{part_name} {token_text}"

        return brand, part_name

    def synonym_match(self, word):
        """Find synonyms for a word to improve part matching."""
        synonyms = []
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonyms.append(lemma.name().lower())
        return synonyms