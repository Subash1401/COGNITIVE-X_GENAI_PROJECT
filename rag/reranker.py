from sentence_transformers import CrossEncoder
from core.config import RERANKER_MODEL
_model=None

def rerank(query, chunks, top_k=5):
    global _model
    if not chunks:return []
    if _model is None:_model=CrossEncoder(RERANKER_MODEL)
    pairs=[(query,c['text']) for c in chunks]
    scores=_model.predict(pairs)
    ranked=[{**c,'rerank_score':float(s)} for c,s in zip(chunks,scores)]
    ranked.sort(key=lambda x:x['rerank_score'],reverse=True)
    return ranked[:top_k]
