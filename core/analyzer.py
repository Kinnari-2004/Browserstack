import re
from collections import Counter

def analyze_words(titles):
    combined = " ".join(titles).lower()
    words = re.findall(r'\b\w+\b', combined)
    counter = Counter(words)

    print("\nWords repeated more than twice:")
    found = False

    for word, count in counter.items():
        if count > 2:
            print(word, ":", count)
            found = True

    if not found:
        print("No words repeated more than twice.")
