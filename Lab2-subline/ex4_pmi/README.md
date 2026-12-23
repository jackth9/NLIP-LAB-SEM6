# Exp 4: PMI and PPMI word association

**Aim:** How to find words that occur together more than by chance.

**Theory:** PMI compares how often two words occur together with how often they would occur together by chance. Positive means they attract each other, negative means they avoid each other. PPMI replaces negative values with 0.

**Equation:** `PMI(a,b) = log2( P(a,b) / (P(a) P(b)) );  PPMI(a,b) = max(0, PMI(a,b))`

**Input:** Brown sentences, stop words removed. Pair = two words within 4 words of each other in a sentence. Only words with count >= 100 and pairs with count >= 3 are used.

**Output:** Top 10 and bottom 5 word pairs ranked by PMI, and the same pairs with PPMI.

**Program:** `ex4.py` (run with `..\..\..\.venv\Scripts\python ex4.py`)

**Sample output:**
```
PMI top: [(('island', 'rhode'), 9.84), (('cent', 'per'), 9.0), (('corps', 'peace'), 8.82), (('states', 'united'), 7.94), (('boys', 'girls'), 7.9), (('soviet', 'union'), 7.88), (('b', 'c'), 7.77), (('division', 'planning'), 7.56), (('ask', 'questions'), 7.36), (('average', 'income'), 7.31)]
PMI bottom: [(('must', 'would'), -1.4), (('af', 'time'), -1.62), (('could', 'must'), -1.64), (('could', 'may'), -1.7), (('may', 'would'), -2.14)]
PPMI top: [(('island', 'rhode'), 9.84), (('cent', 'per'), 9.0), (('corps', 'peace'), 8.82), (('states', 'united'), 7.94), (('boys', 'girls'), 7.9), (('soviet', 'union'), 7.88), (('b', 'c'), 7.77), (('division', 'planning'), 7.56), (('ask', 'questions'), 7.36), (('average', 'income'), 7.31)]
PPMI bottom: [(('must', 'would'), 0), (('af', 'time'), 0), (('could', 'must'), 0), (('could', 'may'), 0), (('may', 'would'), 0)]
```

**Result:** Top pairs are collocations ('rhode island', 'united states'); bottom pairs have negative PMI ('may would') which PPMI turns to 0.
