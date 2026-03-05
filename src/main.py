import json
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.metrics import jaccard_distance

# Download NLTK data if not present
nltk.download('punkt')
nltk.download('stopwords')

# Load quotes
with open('data/quotes.json', 'r') as f:
    quotes = json.load(f)

# Prepare data
stop_words = set(stopwords.words('english'))

def preprocess(text):
    tokens = word_tokenize(text.lower())
    return set([word for word in tokens if word.isalnum() and word not in stop_words])

for quote in quotes:
    quote['processed_set'] = preprocess(quote['quote'] + ' ' + quote['topic'])

def recommend_quotes(user_input, top_n=3):
    user_set = preprocess(user_input)
    similarities = []
    for quote in quotes:
        sim = 1 - jaccard_distance(user_set, quote['processed_set'])
        similarities.append((sim, quote))
    similarities.sort(key=lambda x: x[0], reverse=True)
    top_quotes = [q for sim, q in similarities[:top_n]]
    return top_quotes

def main():
    user_input = input("Enter a topic or mood: ")
    recs = recommend_quotes(user_input)
    print("Recommended quotes:")
    for rec in recs:
        print(f"\"{rec['quote']}\" - {rec['author']} (Topic: {rec['topic']})")

if __name__ == "__main__":
    main()