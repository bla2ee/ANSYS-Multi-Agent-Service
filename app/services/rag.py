from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.services.knowledge_base import list_documents


def rag_query(query: str, top_k: int = 5) -> List[Dict[str, str]]:
    docs = list_documents()
    if not docs:
        return []

    corpus = [d["content"] for d in docs]
    vectorizer = TfidfVectorizer()
    doc_vecs = vectorizer.fit_transform(corpus)
    q_vec = vectorizer.transform([query])

    scores = cosine_similarity(q_vec, doc_vecs).flatten()
    ranked = sorted(zip(docs, scores), key=lambda x: x[1], reverse=True)[:top_k]

    results = []
    for doc, score in ranked:
        results.append(
            {
                "case_id": doc["case_id"],
                "score": f"{score:.4f}",
                "content": doc["content"][:500],
                "metadata": doc["metadata"],
            }
        )
    return results
