import re
from collections import Counter

STOPWORDS = set("""
a an the and or but if then else when while of at by for with about against
between into through during before after above below to from up down in out
on off over under again further once here there all any both each few more
most other some such no nor not only own same so than too very can will just
don is are was were be been being have has had having do does did doing i me
my we our you your he him his she her it its they them their what which who
whom this that these those am would should could also as like get got
""".split())

TEMPLATES = [
    "Explain {} in brief.",
    "What is meant by {}?",
    "Discuss the importance of {}.",
    "Write a short note on {}.",
    "How is {} related to the topic discussed in the lecture?",
]


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in parts if len(s.split()) >= 5]


def tokenize(text):
    words = re.findall(r"[a-zA-Z']+", text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 2]


def get_keywords(text, n=10):
    freq = Counter(tokenize(text))
    return [word for word, _ in freq.most_common(n)]


def summarize(text, num_sentences=5):
    """Frequency-based extractive summary."""
    sentences = split_sentences(text)
    if len(sentences) <= num_sentences:
        return sentences

    freq = Counter(tokenize(text))
    max_freq = max(freq.values())

    scores = {}
    for i, sentence in enumerate(sentences):
        words = tokenize(sentence)
        if not words:
            continue
        # average word importance in the sentence
        scores[i] = sum(freq[w] / max_freq for w in words) / len(words)

    best = sorted(scores, key=scores.get, reverse=True)[:num_sentences]
    best.sort()  # keep original order of the lecture
    return [sentences[i] for i in best]


def generate_questions(text, n=5):
    freq = Counter(tokenize(text))
    candidates = summarize(text, n + 3)
    questions, used = [], set()

    for sentence in candidates:
        words = [w for w in tokenize(sentence) if w not in used]
        if not words:
            continue
        keyword = max(words, key=lambda w: freq[w])
        used.add(keyword)
        template = TEMPLATES[len(questions) % len(TEMPLATES)]
        questions.append(template.format(keyword))
        if len(questions) == n:
            break
    return questions


if __name__ == "__main__":
    sample = (
        "Machine learning is a branch of artificial intelligence. "
        "Machine learning algorithms learn patterns from data. "
        "Supervised learning uses labelled data to train a model. "
        "Unsupervised learning finds hidden structure in unlabelled data. "
        "A trained model can then make predictions on new data. "
        "Overfitting happens when a model memorises the training data. "
        "Good machine learning practice always tests a model on unseen data."
    )
    print("SUMMARY:", summarize(sample, 3))
    print("KEYWORDS:", get_keywords(sample, 5))
    print("QUESTIONS:", generate_questions(sample, 3))