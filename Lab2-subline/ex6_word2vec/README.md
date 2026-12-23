# Exp 6: Word2Vec word similarity

**Aim:** How words used in similar contexts get similar vectors.

**Theory:** Word2Vec trains a small neural network to predict a word from its neighbours (or the reverse); the learned weights become the word vectors. Words in similar contexts end up close in vector space.

**Equation:** `cos(u,v) = (u . v) / (|u| |v|)  between the word vectors`

**Input:** Brown sentences (lowercased). Model: 100 dimensions, window 5, min_count 5, 10 epochs. Target words: government, school, money.

**Output:** 5 most similar words with cosine score for each target word.

**Program:** `ex6.py` (run with `..\..\..\.venv\Scripts\python ex6.py`)

**Sample output:**
```
government [('union', 0.83), ('federal', 0.81), ('administration', 0.8), ('state', 0.8), ('local', 0.8)]
school [('college', 0.81), ('schools', 0.7), ('university', 0.67), ('student', 0.66), ('junior', 0.65)]
money [('job', 0.74), ('care', 0.71), ('trouble', 0.7), ('future', 0.66), ('attention', 0.65)]
```

**Result:** 'government' and 'school' give sensible neighbours; 'money' is weak because Brown is small. A larger corpus or pretrained model improves this (Exp 7 uses GloVe).
