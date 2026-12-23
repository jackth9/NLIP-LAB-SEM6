import math
from collections import Counter
from nltk.corpus import brown, stopwords

stop = set(stopwords.words('english'))
ids = brown.fileids()
docs = [[w.lower() for w in brown.words(i) if w.isalpha() and w.lower() not in stop] for i in ids]
df = Counter(w for d in docs for w in set(d))
N = len(docs)
for i in range(3):
    tf = Counter(docs[i])
    score = {w: tf[w] / len(docs[i]) * math.log(N / df[w]) for w in tf}
    top = sorted(score, key=score.get, reverse=True)[:10]
    print(ids[i], top)
