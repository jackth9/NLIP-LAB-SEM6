from gensim.models import Word2Vec
from nltk.corpus import brown

sents = [[w.lower() for w in s] for s in brown.sents()]
model = Word2Vec(sents, vector_size=100, window=5, min_count=5, epochs=10)
for w in ["government", "school", "money"]:
    print(w, [(x, round(s, 2)) for x, s in model.wv.most_similar(w, topn=5)])
