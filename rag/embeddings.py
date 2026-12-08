from sentence_transformers import SentenceTransformer
from core.config import EMBEDDING_MODEL
_model = None

def model():
    global _model
    if _model is None: _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model

def embed_texts(texts):
    return model().encode(texts, normalize_embeddings=True).tolist()
