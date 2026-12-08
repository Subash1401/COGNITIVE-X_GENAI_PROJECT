from rag.query_engine import expand_query, hyde_query, classify_query
from rag.hybrid_search import hybrid_search, reciprocal_rank_fusion
from rag.reranker import rerank
from rag.compression import deduplicate_and_limit, compress_context
from rag.grounding import build_context, sources
from core.llm import generate

def retrieve(question, use_hyde=True, top_k=5):
    qtype=classify_query(question)
    queries=expand_query(question,3)
    if use_hyde:
        try:queries.append(hyde_query(question))
        except Exception:pass
    result_sets=[hybrid_search(q,top_k=15) for q in queries]
    fused=reciprocal_rank_fusion(result_sets)
    ranked=rerank(question,fused,top_k=12)
    selected=deduplicate_and_limit(ranked,top_k)
    selected=compress_context(question,selected,compressor)
    return {'chunks':selected,'context':build_context(selected),'sources':sources(selected),'query_type':qtype}

def compressor(question, text):
    return generate(f"Extract only facts relevant to the question. Preserve important detail and do not invent.\nQuestion: {question}\nText: {text}")
