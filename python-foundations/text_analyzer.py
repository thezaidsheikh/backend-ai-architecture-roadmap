import re
from collections import Counter


def analyze_text(text):
    words = re.findall(r"\b[\w']+\b", text.lower())
    word_counts = Counter(words)

    return {"word_count": len(words), "most_frequent_words": word_counts.most_common(5)}


if __name__ == "__main__":
    result = analyze_text("Python is great. Python is powerful!")
    print(result)
