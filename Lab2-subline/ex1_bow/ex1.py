from collections import Counter
from nltk.corpus import brown, stopwords

stop = set(stopwords.words('english'))
words = [w.lower() for w in brown.words() if w.isalpha() and w.lower() not in stop]
bow = Counter(words)
print("Top 10:", bow.most_common(10))
print("Top 20:", bow.most_common(20))
