import math
import numpy as np
from collections import Counter
from nltk.corpus import brown, stopwords

stop = set(stopwords.words('english'))
ids = brown.fileids()
docs = [[w.lower() for w in brown.words(i) if w.isalpha() and w.lower() not in stop] for i in ids]
df = Counter(w for d in docs for w in set(d))
vocab = {w: k for k, w in enumerate(df)}
idf = {w: math.log(len(docs) / df[w]) for w in df}

def vec(words):
    v = np.zeros(len(vocab), dtype=np.float32)
    for w, c in Counter(words).items():
        if w in vocab:
            v[vocab[w]] = c / len(words) * idf[w]
    return v

D = np.array([vec(d) for d in docs])
D /= np.linalg.norm(D, axis=1, keepdims=True)
for q in ["government election president", "church god religion", "football game team"]:
    qv = vec(q.split())
    sims = D @ (qv / np.linalg.norm(qv))
    print(q, [(ids[i], round(float(sims[i]), 3)) for i in sims.argsort()[::-1][:5]])
