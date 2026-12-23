# Exp 5: Document ranking with cosine similarity

**Aim:** How to measure similarity between TF-IDF document vectors.

**Theory:** Each document and query is a TF-IDF vector. Cosine similarity measures the angle between two vectors, so it ignores document length. Documents are ranked by their similarity to the query.

**Equation:** `cos(q,d) = (q . d) / (|q| |d|)`

**Input:** TF-IDF vectors of the 500 Brown documents and 3 query strings.

**Output:** Top 5 documents (with score) for each query.

**Program:** `ex5.py` (run with `..\..\..\.venv\Scripts\python ex5.py`)

**Sample output:**
```
government election president [('ca01', 0.184), ('cj37', 0.118), ('ca03', 0.11), ('ch30', 0.107), ('ca06', 0.095)]
church god religion [('cj23', 0.415), ('cd09', 0.241), ('cd16', 0.235), ('cf37', 0.175), ('ck04', 0.174)]
football game team [('ca12', 0.217), ('cf38', 0.153), ('ca15', 0.152), ('ca14', 0.133), ('ca13', 0.103)]
```

**Result:** Top documents share the query's important words (e.g. 'church god religion' -> cj23, a religion text).
