def deduplicate_and_limit(chunks, max_chunks=5):
    out=[];seen=set()
    for c in chunks:
        key=(c.get('metadata',{}).get('filename'),c.get('metadata',{}).get('page'),c.get('text','').strip())
        if not c.get('text','').strip() or key in seen:continue
        seen.add(key);out.append(c)
        if len(out)>=max_chunks:break
    return out

def compress_context(query, chunks, llm_compressor=None):
    if not llm_compressor:return chunks
    compressed=[]
    for c in chunks:
        try:
            text=llm_compressor(query,c['text'])
            compressed.append({**c,'text':text or c['text']})
        except Exception:compressed.append(c)
    return compressed
