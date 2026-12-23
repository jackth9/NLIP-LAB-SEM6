# Exp 2: N-gram frequency ranking

**Aim:** How word sequences carry more context than single words.

**Theory:** An N-gram is a sequence of N consecutive words. Bigrams and trigrams capture phrases ('united states') that single words miss, and they occur less often as N grows.

**Equation:** `count(w1..wn) = occurrences of the sequence;  P(wn | w1..wn-1) = count(w1..wn) / count(w1..wn-1)`

**Input:** Brown corpus words, lowercased, alphabetic only (stop words kept, since phrases need them).

**Output:** Top 10 unigrams, bigrams and trigrams with counts.

**Program:** `ex2.py` (run with `..\..\..\.venv\Scripts\python ex2.py`)

**Sample output:**
```
1 -gram: [('the', 69971), ('of', 36412), ('and', 28853), ('to', 26158), ('a', 23195), ('in', 21337), ('that', 10594), ('is', 10109), ('was', 9815), ('he', 9548)]
2 -gram: [('of the', 9774), ('in the', 6156), ('to the', 3525), ('on the', 2491), ('and the', 2307), ('for the', 1862), ('to be', 1718), ('at the', 1677), ('with the', 1545), ('of a', 1502)]
3 -gram: [('one of the', 404), ('the united states', 337), ('as well as', 238), ('some of the', 179), ('out of the', 174), ('the fact that', 167), ('the end of', 149), ('part of the', 146), ('it was a', 144), ('there was a', 142)]
```

**Result:** Top counts fall from ~70000 (unigram) to ~9800 (bigram) to ~400 (trigram).
