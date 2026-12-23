import math
from collections import Counter
from nltk.corpus import brown, stopwords

stop = set(stopwords.words('english'))
wc, pc = Counter(), Counter()
for s in brown.sents():
    s = [w.lower() for w in s if w.isalpha() and w.lower() not in stop]
    wc.update(s)
    for i, a in enumerate(s):
        for b in s[i + 1:i + 5]:
            if a != b:
                pc[tuple(sorted((a, b)))] += 1
W, P = sum(wc.values()), sum(pc.values())
pmi = {p: math.log2((c / P) / ((wc[p[0]] / W) * (wc[p[1]] / W))) for p, c in pc.items() if c >= 3 and wc[p[0]] >= 100 and wc[p[1]] >= 100}
ranked = sorted(pmi, key=pmi.get, reverse=True)
print("PMI top:", [(p, round(pmi[p], 2)) for p in ranked[:10]])
print("PMI bottom:", [(p, round(pmi[p], 2)) for p in ranked[-5:]])
print("PPMI top:", [(p, round(max(0, pmi[p]), 2)) for p in ranked[:10]])
print("PPMI bottom:", [(p, round(max(0, pmi[p]), 2)) for p in ranked[-5:]])
