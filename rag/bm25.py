from rank_bm25 import BM25Okapi
import re

def tokenize(text):
    return re.findall(r"[\w]+", text.lower())

def bm25_search(query, records, top_k=10):
    if not records: return []
    corpus=[tokenize(r['text']) for r in records]
    engine=BM25Okapi(corpus)
    scores=engine.get_scores(tokenize(query))
    ranked=sorted(zip(records,scores),key=lambda x:x[1],reverse=True)[:top_k]
    return [{**r,'bm25_score':float(s)} for r,s in ranked if s>0]
