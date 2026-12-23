# Lab tutorial: why, how, what (Exp 1-7)

Source note: written from general knowledge, not from a listed textbook (`books/` is empty). Where I say "look into", the standard reference is Jurafsky and Martin, *Speech and Language Processing* (3rd ed.), chapters on regex/tokenization, n-gram language models, and vector semantics/embeddings. I give no page numbers.

## The big picture

A computer cannot read words, only numbers. The 7 experiments climb one ladder:

| Step | Exp | Idea | Text becomes... |
|---|---|---|---|
| 1 | 1 | count words | a table of counts |
| 2 | 2 | count word sequences | counts of phrases |
| 3 | 3 | count, but down-weight common words | a weighted vector per document |
| 4 | 4 | which words go together | a score per word pair |
| 5 | 5 | compare documents | similarity between vectors |
| 6 | 6 | learn meaning from context | a dense vector per word |
| 7 | 7 | compare documents by meaning | dense vector per document |

Exps 1-5 are **count-based** (sparse, exact word matching). Exps 6-7 are **embedding-based** (dense, meaning-based). Exp 5 and Exp 7 do the same job (rank documents for a query) in the two styles, so compare them.

## Shared setup (all experiments)

**Corpus:** the Brown corpus from NLTK: ~1.16 million words, 500 files of 1960s American English text (news, religion, fiction...). One file = one document. It's a *corpus* (plural *corpora*): a large collection of text used for analysis.

**Pre-processing used in the programs:**

| Step | Code | Why |
|---|---|---|
| lowercase | `w.lower()` | "The" and "the" are the same word |
| keep letters only | `w.isalpha()` | drop punctuation and numbers, which are noise here |
| remove stop words | `stopwords.words('english')` | words like "the", "of" are everywhere and tell nothing about topic |

Exp 2 keeps stop words (phrases like "one of the" need them). Exp 6 keeps everything (Word2Vec learns from full context).

**Jargon:** token (one word/piece of text), tokenization (splitting text into tokens), vocabulary (the set of distinct words), stop words, normalization (lowercasing etc.), corpus, document.
**Look into:** tokenization and text normalization; stemming vs lemmatization (not used here, but the natural next step).

---

## Exp 1: Bag of Words

**Why:** the simplest way to see what a text is about is to count its words.

**How:**
1. Take every Brown word, lowercase it, keep letters only, drop stop words.
2. `Counter(words)` counts each word.
3. `most_common(10)` / `(20)` sorts by count.

**What you see:** "one, would, said, new, could, time...". These are frequent but not *topical*: raw counts reward common words. That motivates Exp 3.

**Why "bag":** order is thrown away, as if words were shaken in a bag. "dog bites man" = "man bites dog".

**Jargon:** bag of words (BoW), term frequency, frequency ranking, Zipf's law (a few words are very frequent, most are rare; the top-20 list shows this).
**Look into:** document-term matrix (BoW for many documents at once; Exp 3 and 5 build one), Zipf's law.

**Input -> output:** text -> word:count list.

---

## Exp 2: N-grams

**Why:** single words lose context. "united" and "states" alone are ordinary; "united states" is one concept.

**How:**
1. Lowercase, keep letters only (stop words kept).
2. `ngrams(words, n)` slides a window of n words along the text: for "a b c d" and n=2 you get (a b), (b c), (c d).
3. Count each window and print the top 10 for n = 1, 2, 3.

**What you see:** counts fall fast: ~70,000 (the) -> ~9,800 (of the) -> ~400 (one of the). Longer sequences repeat less often. That is **data sparsity**: most long sequences never appear twice, which is the central problem in language modelling.

**Equation (extension, not in the program):** predict the next word with
`P(w_n | w_1..w_n-1) = count(w_1..w_n) / count(w_1..w_n-1)`.
This is how an n-gram language model guesses the next word.

**Jargon:** unigram, bigram, trigram, n-gram, collocation (words that habitually go together), language model, sparsity, smoothing (fixing zero counts, e.g. Laplace/add-one), perplexity (how well a model predicts text).
**Look into:** n-gram language models, smoothing, perplexity. Your syllabus (unit 2) covers these and asks for hand-worked numeric problems.

**Input -> output:** text -> ranked unigrams/bigrams/trigrams.

---

## Exp 3: TF-IDF

**Why:** a word is *important to a document* if it is frequent **there** but rare **elsewhere**. "the" is frequent everywhere (useless); "jury" is frequent in one document only (informative).

**How:**
1. Make one stop-word-free word list per document (500 lists).
2. **df(w)** = number of documents containing w (`set(d)` so each document counts once).
3. For one document: `TF = count(w, d) / len(d)`, `IDF = log(N / df(w))`, `score = TF x IDF`.
4. Sort by score, print top 10 for the first 3 documents.

**Equation:** `TF-IDF(w,d) = [count(w,d) / len(d)] x log(N / df(w))`

**Worked mini example:** N = 500. A word in 1 document: IDF = log(500/1) = 6.2. A word in all 500: IDF = log(1) = 0, so the score is 0 whatever the TF. That is the "words common to most documents rank lower" in your aim.

**What you see:** ca01 -> fulton, jury, county, election: names/topics specific to that file.

**Pitfalls:** many variants exist (log base, +1 smoothing, raw count instead of TF ratio). The program uses natural log and the plain ratio, so don't expect numbers to match another tool's. IDF of 0 gives score 0 even for a frequent word.

**Jargon:** term frequency (TF), document frequency (df), inverse document frequency (IDF), weighting, keyword extraction, sparse vector.
**Look into:** tf-idf variants (sublinear tf, smoothed idf), BM25 (the modern search ranking function that improves on tf-idf), information retrieval.

**Input -> output:** collection of documents -> top keywords per document.

---

## Exp 4: PMI and PPMI

**Why:** which words are *associated*? Frequent words co-occur by chance simply because they are frequent. PMI asks: do they occur together **more than chance predicts**?

**How:**
1. For each sentence (stop words removed), pair each word with the next 4 words after it (a **window** of 4). Pairs are sorted so (a,b) = (b,a).
2. `wc` = word counts, `pc` = pair counts. `W` = total words, `P` = total pairs.
3. `P(a,b) = pc/P`, `P(a) = wc[a]/W`.
4. `PMI = log2( P(a,b) / (P(a) P(b)) )`.
5. Only words with count >= 100 and pairs with count >= 3 are kept (rare words give huge, unreliable PMI).
6. PPMI = `max(0, PMI)`.

**Reading the number:**
- PMI > 0: together more than chance (rhode-island 9.8).
- PMI = 0: independent.
- PMI < 0: together less than chance ("may would" -2.1: two modal verbs rarely sit next to each other).
- PPMI clips negatives to 0, because negative values are noisy (needs huge data to estimate "less than chance") and not very useful.

**Pitfalls:** PMI is **biased toward rare words** (a pair seen once can score very high), hence the count filters. This is why the filter values matter, and I chose them so that negative PMI appears at all.

**Jargon:** co-occurrence, context window, joint vs marginal probability, mutual information, collocation, association measure, independence.
**Look into:** probability basics (joint, marginal, independence), information theory (log2 = bits), co-occurrence matrices, and the bigger idea that **PPMI rows are word vectors** (the bridge to embeddings in Exp 6).

**Input -> output:** sentences -> ranked word pairs with PMI/PPMI.

---

## Exp 5: Document ranking with cosine similarity

**Why:** given a query, find the most relevant documents. This is the core of search (information retrieval).

**How:**
1. Build a TF-IDF vector for each of the 500 documents. The vector has one slot per vocabulary word (~40k slots); most are 0.
2. Divide each document vector by its length so it has length 1.
3. Build the query vector the same way (using the documents' IDF values; query words not in the vocabulary are ignored).
4. `D @ query` = a dot product with every document at once = cosine similarity.
5. Sort, print the top 5.

**Equation:** `cos(q,d) = (q . d) / (|q| |d|)`. It is the cosine of the angle between the vectors: 1 = same direction, 0 = nothing in common (all TF-IDF values are >= 0, so no negatives).

**Why cosine and not distance:** a long document has bigger numbers than a short one on the same topic. Cosine looks only at direction, so length doesn't matter.

**Limit:** needs the **same words** in query and document. "automobile" will not match "car". Exp 7 fixes this.

**Jargon:** vector space model, dot product, norm / vector length, unit vector, cosine similarity, query, retrieval, ranking, sparse vs dense.
**Look into:** vector space model, linear algebra basics (dot product, norm), information retrieval evaluation (precision/recall).

**Input -> output:** query + document collection -> top 5 documents with scores.

---

## Exp 6: Word2Vec

**Why:** TF-IDF treats "car" and "automobile" as unrelated columns. Meaning needs a different idea: **"you shall know a word by the company it keeps"** (the *distributional hypothesis*). Words used in similar contexts have similar meanings.

**How:**
1. Feed Brown sentences (lowercased) to `Word2Vec`.
2. Parameters: `vector_size=100` (each word becomes 100 numbers), `window=5` (look 5 words either side), `min_count=5` (ignore words seen < 5 times), `epochs=10` (passes over the data).
3. A tiny neural network learns to predict a word from its neighbours. The training goal itself is thrown away; the **learned weights are the vectors**.
4. `most_similar(w)` finds words whose vectors have the highest cosine to w's vector.

**Two flavours:** CBOW (predict word from its context) and skip-gram (predict context from the word). gensim's default, used here, is CBOW (`sg=0`). Training uses *negative sampling* (default 5) so it doesn't have to score the whole vocabulary each step.

**What you see:** government -> union, federal, administration (good). money -> job, care, trouble (weak). Brown is only ~1M words; Word2Vec normally needs billions. This is the "quality improves with a larger corpus or pretrained model" in your aim.

**Dense vs sparse:** 100 numbers per word, almost all non-zero, instead of 40,000 mostly-zero numbers. Close = similar meaning.

**Jargon:** embedding, dense vector, distributional hypothesis, context window, CBOW, skip-gram, negative sampling, epoch, hyperparameter, vocabulary, cosine similarity, OOV (out-of-vocabulary: a word with no vector).
**Look into:** neural network basics (weights, training, gradient descent), word2vec papers by Mikolov et al. (2013), GloVe, and the famous analogy `king - man + woman ~ queen`. Next generation: contextual embeddings (BERT).

**Input -> output:** sentences -> a vector per word; target word -> 5 nearest words.

---

## Exp 7: Document ranking with embeddings

**Why:** Exp 5 fails when query and document use different words for the same idea. Embeddings put related words near each other, so matching works on meaning.

**How:**
1. Load **GloVe 50d**: pretrained vectors (50 numbers per word, trained by Stanford on Wikipedia + Gigaword, ~6 billion words). We reuse their learning instead of training on small Brown.
2. A document vector = the **average** of its words' vectors (words missing from GloVe are skipped). Normalise to length 1.
3. The query vector is built the same way.
4. Cosine against every document, print the top 5.

**Equation:** `doc_vec = mean(word vectors)`; `cos(q,d) = (q . d) / (|q| |d|)`.

**Why scores are all ~0.8+:** averaging many vectors drags every document toward the "average English" direction, so all documents look alike. **Only the ranking matters**, not the absolute value.

**Limits:** averaging loses word order and weighting (every word counts equally, "the" excluded only because of the stop list); one fixed vector per word means "bank" (river) = "bank" (money). The Word2Vec file `ex7_word2vec.py` does the same with Google News vectors (300d); not run.

**Jargon:** pretrained embeddings, transfer (reusing what was learned elsewhere), GloVe, dimension, mean pooling / averaging, semantic similarity, polysemy (one word, many meanings), OOV.
**Look into:** GloVe paper (Pennington et al. 2014), sentence embeddings (SBERT) as the modern replacement for averaging, and evaluating retrieval.

**Input -> output:** query + documents + pretrained vectors -> top 5 documents.

---

## Compare Exp 5 and Exp 7

| | Exp 5 TF-IDF | Exp 7 embeddings |
|---|---|---|
| vector | ~40,000 numbers, mostly 0 | 50 numbers, all filled |
| matches | exact words | meaning |
| needs training data | no | yes (pretrained) |
| weakness | synonyms missed | loses word order, polysemy, hard to explain why |
| strength | transparent, fast | finds related words |

## Glossary (A-Z)

Bag of words; bigram; BM25; CBOW; collocation; context window; corpus; cosine similarity; dense vector; distributional hypothesis; document frequency; dot product; embedding; epoch; GloVe; hyperparameter; IDF; information retrieval; joint/marginal probability; language model; lemmatization; mutual information; n-gram; negative sampling; norm; OOV; PMI; PPMI; polysemy; pretrained; query; skip-gram; smoothing; sparse vector; sparsity; stemming; stop words; term frequency; tf-idf; token; tokenization; trigram; unigram; vector space model; vocabulary; Word2Vec; Zipf's law.

## Suggested study order

1. Probability basics (joint, marginal) -> Exp 4 makes sense.
2. Vectors, dot product, norm -> Exp 5, 7.
3. Tokenization/normalization -> all.
4. N-gram language models + smoothing -> Exp 2 extension (syllabus unit 2).
5. Neural network basics -> Exp 6.
6. Then BM25 and BERT/SBERT as "what comes next".
