# Exp 7: Document ranking with embeddings

**Aim:** How meaning-based similarity differs from word matching.

**Theory:** Each document and query is the average of its pretrained GloVe 50d word vectors. Cosine similarity then matches meaning, so a document can match a query without sharing its exact words.

**Equation:** `doc_vec = mean of word vectors;  cos(q,d) = (q . d) / (|q| |d|)`

**Input:** Brown documents (stop words removed), 3 query strings, and GloVe 50d (glove-wiki-gigaword-50, downloaded as glove50.gz in this folder).

**Output:** Top 5 documents (with score) for each query.

**Program:** `ex7.py` (GloVe) (run with `..\..\..\.venv\Scripts\python ex7.py`)

**Sample output:**
```
government election president [('ca07', 0.864), ('ca37', 0.857), ('ca06', 0.854), ('cj37', 0.841), ('ca01', 0.837)]
church god religion [('cd16', 0.861), ('cd04', 0.803), ('cd03', 0.798), ('cf37', 0.793), ('cd06', 0.786)]
football game team [('ca12', 0.828), ('ca15', 0.823), ('ca14', 0.819), ('ca13', 0.807), ('ca11', 0.8)]
```

**Result:** Scores are all high (0.8+) because averaged vectors are close together, so look at the ranking, not the value. Rankings are similar to Exp 5 here (same news-category files), but embeddings can also match documents that use different words.

**Word2Vec version:** `ex7_word2vec.py` is the same program using the pretrained Google News Word2Vec model (300d, ~1.6 GB, file `GoogleNews-vectors-negative300.bin` in this folder). It has not been run or tested; the file is not downloaded.
