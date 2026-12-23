from collections import Counter
from nltk.corpus import brown
from nltk import ngrams

words = [w.lower() for w in brown.words() if w.isalpha()]
for n in (1, 2, 3):
    c = Counter(ngrams(words, n))
    print(n, "-gram:", [(" ".join(g), f) for g, f in c.most_common(10)])
