import numpy as np
import gzip
from nltk.corpus import brown, stopwords

wv = {}
for line in gzip.open("glove50.gz", "rt", encoding="utf8"):
    p = line.split()
    wv[p[0]] = np.array(p[1:], dtype=np.float32)
stop = set(stopwords.words('english'))
ids = brown.fileids()

def vec(words):
    v = np.mean([wv[w] for w in words if w in wv], axis=0)
    return v / np.linalg.norm(v)

D = np.array([vec([w.lower() for w in brown.words(i) if w.isalpha() and w.lower() not in stop]) for i in ids])
for q in ["government election president", "church god religion", "football game team"]:
    sims = D @ vec(q.split())
    print(q, [(ids[i], round(float(sims[i]), 3)) for i in sims.argsort()[::-1][:5]])
