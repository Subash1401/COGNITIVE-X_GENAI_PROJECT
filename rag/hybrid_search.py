from rag.embeddings import embed_texts
from rag.vector_store import vector_search, all_records
from rag.bm25 import bm25_search

def reciprocal_rank_fusion(result_lists, k=60):
    scores, rows = {}, {}
    for results in result_lists:
        for rank, row in enumerate(results,1):
            key=row.get('id') or (row['metadata'].get('filename'),row['metadata'].get('page'),row['text'])
            rows[key]=row; scores[key]=scores.get(key,0)+1/(k+rank)
    return [{**rows[key], 'rrf_score':score} for key,score in sorted(scores.items(),key=lambda x:x[1],reverse=True)]

def hybrid_search(query, top_k=10):
    records=all_records()
    if not records:return []
    qemb=embed_texts([query])[0]
    vs=vector_search(qemb,top_k)
    bs=bm25_search(query,records,top_k)
    return reciprocal_rank_fusion([vs,bs])[:top_k]
