import math
import re
from collections import Counter

from rank_bm25 import BM25Okapi

# Store uploaded documents and their indexes
document_store = {}


# TEXT CHUNKING
def create_chunks(text, chunk_size=100, overlap=20):

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# TOKENIZATION
def tokenize(text):
    return re.findall(r"\b[a-zA-Z0-9_]+\b", text.lower())


# TF-IDF INDEXING WITHOUT SCIKIT-LEARN OR SCIPY
def build_tfidf(chunks):

    tokenized = [tokenize(chunk) for chunk in chunks]

    vocabulary = set()

    for tokens in tokenized:
        vocabulary.update(tokens)

    document_frequency = Counter()

    for tokens in tokenized:
        document_frequency.update(set(tokens))

    total_documents = len(chunks)
    vectors = []

    for tokens in tokenized:

        term_frequency = Counter(tokens)
        vector = {}

        for term, count in term_frequency.items():

            tf = count / max(len(tokens), 1)

            idf = math.log(
                (1 + total_documents) /
                (1 + document_frequency[term])
            ) + 1

            vector[term] = tf * idf

        norm = math.sqrt(sum(value ** 2 for value in vector.values()))

        if norm:
            vector = {
                term: value / norm
                for term, value in vector.items()
            }

        vectors.append(vector)

    return vocabulary, vectors, document_frequency


def cosine_similarity(query_vector, document_vector):

    return sum(
        value * document_vector.get(term, 0)
        for term, value in query_vector.items()
    )


def query_tfidf(query, document):

    tokens = tokenize(query)
    counts = Counter(tokens)
    total_documents = len(document["chunks"])

    query_vector = {}

    for term, count in counts.items():

        df = document["document_frequency"].get(term, 0)

        tf = count / max(len(tokens), 1)

        idf = math.log(
            (1 + total_documents) / (1 + df)
        ) + 1

        query_vector[term] = tf * idf

    norm = math.sqrt(
        sum(value ** 2 for value in query_vector.values())
    )

    if norm:
        query_vector = {
            term: value / norm
            for term, value in query_vector.items()
        }

    return [
        cosine_similarity(query_vector, vector)
        for vector in document["vectors"]
    ]


# ADD AND INDEX DOCUMENT
def add_document(document_id, filename, extracted_pages):

    all_chunks = []
    chunk_metadata = []

    for page in extracted_pages:

        page_number = page["page"]
        page_text = page["text"]

        chunks = create_chunks(page_text)

        for chunk in chunks:

            all_chunks.append(chunk)

            chunk_metadata.append({
                "page": page_number,
                "text": chunk,
                "filename": filename
            })

    if not all_chunks:
        raise ValueError("No extractable text found in PDF.")

    vocabulary, vectors, document_frequency = build_tfidf(all_chunks)

    tokenized_chunks = [
        tokenize(chunk)
        for chunk in all_chunks
    ]

    bm25 = BM25Okapi(tokenized_chunks)

    document_store[document_id] = {
        "filename": filename,
        "chunks": all_chunks,
        "metadata": chunk_metadata,
        "vocabulary": vocabulary,
        "vectors": vectors,
        "document_frequency": document_frequency,
        "bm25": bm25
    }

    return {
        "document_id": document_id,
        "filename": filename,
        "total_chunks": len(all_chunks),
        "vocabulary_size": len(vocabulary),
        "retrieval": "TF-IDF + BM25 Hybrid Retrieval",
        "status": "indexed successfully"
    }


# HYBRID RETRIEVAL
def search_documents(document_id, query, top_k=5):

    if document_id not in document_store:
        raise ValueError("Document not found. Upload it first.")

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    document = document_store[document_id]

    # TF-IDF similarity
    tfidf_scores = query_tfidf(query, document)

    # BM25 keyword relevance
    tokenized_query = tokenize(query)

    bm25_scores = document["bm25"].get_scores(tokenized_query)

    # Normalize scores
    tfidf_max = max(tfidf_scores, default=0)
    bm25_max = max(bm25_scores, default=0)

    if tfidf_max > 0:
        tfidf_scores = [score / tfidf_max for score in tfidf_scores]

    if bm25_max > 0:
        bm25_scores = [score / bm25_max for score in bm25_scores]

    # Combine retrieval scores
    hybrid_scores = [
        0.5 * tfidf + 0.5 * bm25
        for tfidf, bm25 in zip(tfidf_scores, bm25_scores)
    ]

    # Rank chunks
    top_indices = sorted(
        range(len(hybrid_scores)),
        key=lambda idx: hybrid_scores[idx],
        reverse=True
    )[:top_k]

    results = []

    for idx in top_indices:

        if hybrid_scores[idx] <= 0:
            continue

        results.append({
            "text": document["metadata"][idx]["text"],
            "page": document["metadata"][idx]["page"],
            "filename": document["metadata"][idx]["filename"],
            "similarity_score": float(hybrid_scores[idx]),
            "tfidf_score": float(tfidf_scores[idx]),
            "bm25_score": float(bm25_scores[idx])
        })

    return results