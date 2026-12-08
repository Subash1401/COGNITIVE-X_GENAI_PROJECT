from core.llm import generate

def expand_query(query, count=3):
    prompt=f"Create {count} short, semantically distinct search queries for this user question. Return one query per line, no numbering.\nQuestion: {query}"
    try:
        lines=[x.strip('- ').strip() for x in generate(prompt).splitlines() if x.strip()]
        return [query]+lines[:count]
    except Exception:
        return [query]

def hyde_query(query):
    prompt=f"Write a short hypothetical passage that could answer this question. Do not label it.\nQuestion: {query}"
    return generate(prompt)

def classify_query(query):
    q=query.lower()
    if any(w in q for w in ['summarize','summary','overview']):return 'SUMMARY'
    if any(w in q for w in ['compare','difference','versus','vs']):return 'COMPARISON'
    if any(w in q for w in ['analyze','analysis','why','evaluate']):return 'ANALYSIS'
    return 'FACTUAL'
