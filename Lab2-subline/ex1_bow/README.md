# Exp 1: Bag of Words frequency ranking

**Aim:** How documents are represented by word counts.

**Theory:** Bag of Words represents text as unordered word counts, ignoring grammar and word order. Frequent content words show what the text is about. Stop words are removed so that 'the', 'of' do not dominate.

**Equation:** `count(w) = number of times word w occurs in the text`

**Input:** Brown corpus text (1.16M words), lowercased, alphabetic words only, stop words removed.

**Output:** Top 10 and top 20 most frequent words with counts.

**Program:** `ex1.py` (run with `..\..\..\.venv\Scripts\python ex1.py`)

**Sample output:**
```
Top 10: [('one', 3292), ('would', 2714), ('said', 1961), ('new', 1635), ('could', 1601), ('time', 1598), ('two', 1412), ('may', 1402), ('first', 1361), ('like', 1292)]
Top 20: [('one', 3292), ('would', 2714), ('said', 1961), ('new', 1635), ('could', 1601), ('time', 1598), ('two', 1412), ('may', 1402), ('first', 1361), ('like', 1292), ('man', 1207), ('even', 1170), ('made', 1125), ('also', 1069), ('many', 1030), ('must', 1013), ('af', 996), ('back', 966), ('years', 950), ('much', 937)]
```

**Result:** The top words are generic ('one', 'would', 'said'): raw counts favour common words, which is why Exp 3 uses TF-IDF.
