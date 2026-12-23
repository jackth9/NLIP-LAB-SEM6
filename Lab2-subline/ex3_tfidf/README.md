# Exp 3: TF-IDF keyword ranking

**Aim:** Why a frequent word is not always an important one.

**Theory:** TF-IDF weighs a word by how often it occurs in a document (TF) times how rare it is across documents (IDF). Words common to most documents get a low score; words specific to a document get a high score.

**Equation:** `TF(w,d) = count(w,d) / len(d);  IDF(w) = log(N / df(w));  TF-IDF = TF x IDF   (N = number of documents, df = documents containing w)`

**Input:** The 500 Brown documents (each file is one document), stop words removed.

**Output:** Top 10 keywords for each of the first 3 documents.

**Program:** `ex3.py` (run with `..\..\..\.venv\Scripts\python ex3.py`)

**Sample output:**
```
ca01 ['fulton', 'jury', 'election', 'county', 'hartsfield', 'pelham', 'resolution', 'vandiver', 'highway', 'bonds']
ca02 ['texas', 'dallas', 'adc', 'bill', 'parkhouse', 'austin', 'deaf', 'cotten', 'grover', 'committee']
ca03 ['grants', 'karns', 'wexler', 'medical', 'dental', 'ward', 'payroll', 'precinct', 'president', 'defendants']
```

**Result:** Keywords are document-specific ('fulton', 'jury', 'county' for ca01) rather than generic words.
